# Run a workflow from your own program

Your program can start a workflow you have published, answer its forms and use its result, with Designer and Dedoctive UI closed. Dedoctive only has to be running.

| Folder | Needs | Run it |
| --- | --- | --- |
| [python](python) | Python 3.9 or later | `python example.py` |
| [javascript](javascript) | Node.js 20 or later | `node example.mjs` |

There is nothing else to install. Open a terminal in the folder and run the command. Each example runs Tutorial-2, which needs no API key, once for each of two numbers:

```
UserForm asks for ['scriptInputValue']
10 gives 420
UserForm asks for ['scriptInputValue']
25 gives 1050
```

If you changed `DESIGNER_PORT`, set `DEDOCTIVE_URL` to Designer's address followed by `/api`, such as `http://127.0.0.1:4100/api`.

To use it in your own program, copy `dedoctive.py` or `dedoctive.mjs` into it:

```python
from dedoctive import WorkflowRun

run = WorkflowRun("Tutorial-2")
run.start()
while run.form:
    run.answer({"scriptInputValue": 10})
print(run.data["result"])
```

## Use a workflow as an agent in Google ADK

If you build agents with Google's [Agent Development Kit](https://google.github.io/adk-docs/), a workflow can be one of them. In the python folder, `dedoctive_adk.py` makes an `LlmAgent` that runs a workflow and fills in its forms from the conversation. It asks the user for anything they haven't said.

```python
from dedoctive_adk import workflow_agent

calculator = workflow_agent("calculator", "Tutorial-2", "Multiplies a whole number by the company's standard factor.", "gemini-3.5-flash")
root_agent = LlmAgent(name="assistant", model="gemini-3.5-flash", instruction="...", sub_agents=[calculator])
```

`example_adk.py` is a complete program, with an assistant that hands over to the workflow. It needs a model key of your own, as the agents run in your program:

1. Run `pip install "google-adk>=2"`, and set `GOOGLE_API_KEY` to your Gemini key. For another provider, also run `pip install litellm`, then set its key, such as `ANTHROPIC_API_KEY`, and `MODEL`, such as `anthropic/claude-sonnet-5-6`.
2. Run `python example_adk.py`, and type `Please apply the standard factor to my number`. The agent starts the workflow, which waits at its form, and asks you for the number.
3. Type `12`. The agent answers the form, and tells you the result: 504. Press Enter on an empty line to stop.

- **The model decides when to run the workflow and what to put in its forms. The steps inside it run as you drew them**, so put checks and limits in the workflow, and don't rely on the agent for a person's approval.
- **The result goes to the agent's model:** what the workflow's Display tasks showed or, if they showed nothing, its variables. End the workflow with a Display task to choose what the model sees.

## What you need to know

- **Forms:** `run.form` has the form's `name`, `message`, JSON `schema` and starting `data`. Answer with a value for each field, by its name in the schema. Forms that take an uploaded file aren't covered by these samples.
- **Answering later:** a run waits at a form for as long as you like. Keep `thread_id` and `form` (in JavaScript, `threadId` and `form`), then make a `WorkflowRun` from them when the answer arrives, such as in a web app's next request.
- **Starting data:** `run.start({"customer": "Acme"})` gives the workflow a variable named `customer`.
- **Results:** `run.data` has the workflow's variables, but only for someone who may debug the workflow, as you may on your own installation. Anyone else gets only what its Display tasks show, in `run.displays`. End a workflow that other people's programs will run with a Display task of format JSON.
- **Errors:** a run that fails raises `WorkflowError`. You can have two runs working at once: another is refused with the code `DEDOCTIVE_USER_LIMIT`, so try it again later. A run waiting at a form doesn't count.
- **Call it from a server or script, not a web page.** Dedoctive doesn't answer pages from other addresses.
- **Signing in:** an installation without sign-in needs nothing more. One with Google sign-in needs `token`, a signed-in user's access token, which lasts an hour.
- **Limits:** each run counts towards the 50 a day in development mode. [LICENSE.txt](../LICENSE.txt) says what you may use the Developer Edition for.

The samples use [AG-UI](https://docs.ag-ui.com), an open protocol over HTTP, so you can do the same in any language.
