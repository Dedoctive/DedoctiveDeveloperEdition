"""Makes a Dedoctive workflow an agent in your Google ADK program. Needs google-adk 2 or later, and dedoctive.py beside it."""
import asyncio

from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext

from dedoctive import API_URL, WorkflowError, WorkflowRun

INSTRUCTION = """You run the workflow "{workflow}" for the user. {description}
Call start_workflow to start it. While its status is "waiting", it needs its form answered: call answer_form with a value
for each field in the form's schema. Take the values only from what the user has said. If one is missing, ask for it,
and never make one up. When its status is "finished", tell the user the result. If it "failed", tell them the error."""


def workflow_agent(name, workflow, description, model, url=API_URL, token=None):
    """An LlmAgent that runs a published workflow, and fills in its forms from the conversation."""
    key = f"{name}_run"  # where the session keeps the run while it waits for an answer

    async def step(run, context, action, *args):
        try:
            await asyncio.to_thread(action, *args)
        except WorkflowError as error:
            return {"status": "failed", "error": str(error)}
        if run.form:
            context.state[key] = {"thread_id": run.thread_id, "form": run.form}
            return {"status": "waiting", "form": run.form}
        context.state[key] = None
        # What it returns goes to the model, so the variables are sent only if the workflow showed nothing
        return {"status": "finished", "result": run.displays or run.data}

    async def start_workflow(tool_context: ToolContext) -> dict:
        """Starts the workflow. Returns its status, with the form to answer if it is waiting."""
        run = WorkflowRun(workflow, url=url, token=token)
        return await step(run, tool_context, run.start)

    async def answer_form(values: dict, tool_context: ToolContext) -> dict:
        """Answers the form the workflow waits at, and continues it.

        Args:
            values: a value for each field, by its name in the form's schema.
        """
        waiting = tool_context.state.get(key)
        if not waiting:
            return {"status": "failed", "error": "The workflow isn't waiting for an answer. Start it first."}
        run = WorkflowRun(workflow, url=url, token=token, **waiting)
        return await step(run, tool_context, run.answer, values)

    return LlmAgent(name=name, model=model, description=description, tools=[start_workflow, answer_form],
                    instruction=lambda _: INSTRUCTION.format(workflow=workflow, description=description))
