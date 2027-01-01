// Runs Dedoctive workflows from your own program. Needs Node.js 20 or later, and nothing else installed.

// Designer's address, followed by /api
const API_URL = process.env.DEDOCTIVE_URL ?? "http://127.0.0.1:4000/api";

/** A run that failed or was refused. code is set if the server gave one. */
export class WorkflowError extends Error {
  constructor(message, code) {
    super(message);
    this.code = code;
  }
}

/**
 * One run of a published workflow. After start() or answer(), either form is the form it waits at, or it has finished.
 * threadId and form are all you need to keep to answer a form later, even from another process.
 */
export class WorkflowRun {
  constructor(workflow, { url = API_URL, token, threadId = crypto.randomUUID(), form = null } = {}) {
    Object.assign(this, { workflow, url, token, threadId });
    this.form = form;   // { id, name, message, schema, data } while the run waits for an answer
    this.displays = []; // what the workflow's Display tasks showed: { format, content }
    this.data = {};     // the workflow's variables when it finished, if you may debug the workflow
  }

  /** Starts the workflow. inputs become variables in it. */
  async start(inputs = {}) {
    const message = { role: "user", content: this.workflow };
    // allEvents asks for the workflow's variables too, which fill in data
    await this.#send(message, { workflow: this.workflow, workflowInput: inputs, allEvents: true });
  }

  /** Answers the form the run waits at, and continues. */
  async answer(formData) {
    await this.#send({ role: "tool", toolCallId: this.form.id, content: JSON.stringify({ formData }) }, {});
  }

  async #send(message, options) {
    const response = await fetch(`${this.url}/agui`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "text/event-stream",
        ...(this.token && { Authorization: `Bearer ${this.token}` }),
      },
      body: JSON.stringify({
        threadId: this.threadId,
        runId: crypto.randomUUID(),
        messages: [{ id: crypto.randomUUID(), ...message }],
        forwardedProps: options,
        state: {},
        tools: [],
        context: [],
      }),
    }).catch((error) => {
      throw new WorkflowError(`Dedoctive can't be reached at ${this.url}: ${error.cause?.code ?? error.message}`);
    });
    if (!response.ok) throw new WorkflowError(`${this.url} answered ${response.status}: ${await response.text()}`);
    await this.#read(events(response.body));
  }

  async #read(stream) {
    const calls = new Map();
    let result = null;
    let state = {};
    for await (const event of stream) {
      if (event.type === "TOOL_CALL_START") calls.set(event.toolCallId, { name: event.toolCallName, args: "" });
      else if (event.type === "TOOL_CALL_ARGS") calls.get(event.toolCallId).args += event.delta;
      else if (event.type === "TOOL_CALL_RESULT" && event.toolCallId === "workflowResponse") result = JSON.parse(event.content);
      else if (event.type === "STATE_SNAPSHOT") state = event.snapshot;
      else if (event.type === "RUN_ERROR") throw new WorkflowError(event.message, event.code);
    }

    // A workflow that fails still ends its stream normally: the error is in its status
    const error = state.dedoctiveStatus?.error;
    if (error) throw new WorkflowError(error.message);

    this.form = null;
    for (const [id, call] of calls) {
      if (call.name === "dedoctive_display") {
        const { format, content } = JSON.parse(call.args);
        this.displays.push({ format, content });
      } else if (call.name === "dedoctive_request_input") {
        const asked = JSON.parse(call.args);
        const { schema, formData } = asked.response_schema.form;
        this.form = { id, name: asked.bpmnName, message: asked.message, schema, data: formData ?? {} };
      }
    }
    if (!this.form) {
      if (!result) throw new WorkflowError("The workflow stopped before it finished");
      this.data = result.taskData ?? {};
    }
  }
}

async function* events(body) {
  let text = "";
  for await (const chunk of body.pipeThrough(new TextDecoderStream())) {
    const lines = (text + chunk).split("\n");
    text = lines.pop();
    for (const line of lines) if (line.startsWith("data:")) yield JSON.parse(line.slice(5));
  }
}
