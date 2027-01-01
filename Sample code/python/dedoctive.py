"""Runs Dedoctive workflows from your own program. Needs Python 3.9 or later, and nothing else installed."""
import json
import os
import urllib.error
import urllib.request
import uuid

# Designer's address, followed by /api. On Windows, Python takes 2 seconds longer to reach localhost than 127.0.0.1
API_URL = os.environ.get("DEDOCTIVE_URL", "http://127.0.0.1:4000/api")


class WorkflowError(Exception):
    """A run that failed or was refused. code is set if the server gave one."""

    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class WorkflowRun:
    """One run of a published workflow. After start() or answer(), either form is the form it waits at, or it has finished.

    thread_id and form are all you need to keep to answer a form later, even from another process."""

    def __init__(self, workflow=None, url=API_URL, token=None, thread_id=None, form=None, timeout=600):
        self.workflow = workflow
        self.url = url
        self.token = token
        self.thread_id = thread_id or str(uuid.uuid4())
        self.form = form        # {"id", "name", "message", "schema", "data"} while the run waits for an answer
        self.displays = []      # what the workflow's Display tasks showed: {"format", "content"}
        self.data = {}          # the workflow's variables when it finished, if you may debug the workflow
        self.timeout = timeout  # seconds without hearing from the server

    def start(self, inputs=None):
        """Starts the workflow. inputs become variables in it."""
        message = {"role": "user", "content": self.workflow}
        # allEvents asks for the workflow's variables too, which fill in data
        self._send(message, {"workflow": self.workflow, "workflowInput": inputs or {}, "allEvents": True})

    def answer(self, form_data):
        """Answers the form the run waits at, and continues."""
        content = json.dumps({"formData": form_data})
        self._send({"role": "tool", "toolCallId": self.form["id"], "content": content}, {})

    def _send(self, message, options):
        body = {"threadId": self.thread_id, "runId": str(uuid.uuid4()), "messages": [{"id": str(uuid.uuid4()), **message}],
                "forwardedProps": options, "state": {}, "tools": [], "context": []}
        headers = {"Content-Type": "application/json", "Accept": "text/event-stream"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(f"{self.url}/agui", json.dumps(body).encode(), headers)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                self._read(json.loads(line[5:]) for line in response if line.startswith(b"data:"))
        except urllib.error.HTTPError as error:
            raise WorkflowError(f"{self.url} answered {error.code}: {error.read().decode(errors='replace')}") from error
        except urllib.error.URLError as error:
            raise WorkflowError(f"Dedoctive can't be reached at {self.url}: {error.reason}") from error

    def _read(self, events):
        calls, result, state = {}, None, {}
        for event in events:
            kind = event["type"]
            if kind == "TOOL_CALL_START":
                calls[event["toolCallId"]] = {"name": event["toolCallName"], "args": ""}
            elif kind == "TOOL_CALL_ARGS":
                calls[event["toolCallId"]]["args"] += event["delta"]
            elif kind == "TOOL_CALL_RESULT" and event["toolCallId"] == "workflowResponse":
                result = json.loads(event["content"])
            elif kind == "STATE_SNAPSHOT":
                state = event["snapshot"]
            elif kind == "RUN_ERROR":
                raise WorkflowError(event["message"], event.get("code"))

        # A workflow that fails still ends its stream normally: the error is in its status
        error = (state.get("dedoctiveStatus") or {}).get("error")
        if error:
            raise WorkflowError(error["message"])

        self.form = None
        for call_id, call in calls.items():
            if call["name"] == "dedoctive_display":
                shown = json.loads(call["args"])
                self.displays.append({"format": shown.get("format"), "content": shown.get("content")})
            elif call["name"] == "dedoctive_request_input":
                asked = json.loads(call["args"])
                form = asked["response_schema"]["form"]
                self.form = {"id": call_id, "name": asked.get("bpmnName"), "message": asked.get("message"),
                             "schema": form["schema"], "data": form.get("formData") or {}}
        if self.form is None:
            if result is None:
                raise WorkflowError("The workflow stopped before it finished")
            self.data = result.get("taskData", {})
