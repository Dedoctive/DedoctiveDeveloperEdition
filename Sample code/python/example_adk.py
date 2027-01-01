"""A Google ADK program with two agents: an assistant, and Tutorial-2 as an agent it can hand over to."""
import asyncio
import os

from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner

from dedoctive_adk import workflow_agent

MODEL = os.environ.get("MODEL", "gemini-3.5-flash")
if "/" in MODEL:  # another provider's model, such as anthropic/claude-sonnet-5-6, which needs litellm
    from google.adk.models.lite_llm import LiteLlm
    MODEL = LiteLlm(model=MODEL)

calculator = workflow_agent("calculator", "Tutorial-2", "Multiplies a whole number by the company's standard factor.", MODEL)

root_agent = LlmAgent(
    name="assistant",
    model=MODEL,
    instruction="Help the user. For anything about the company's standard factor, hand over to calculator.",
    sub_agents=[calculator],
)


async def main():
    runner = InMemoryRunner(agent=root_agent)
    while question := input("You: "):
        for event in await runner.run_debug(question, quiet=True):
            for part in (event.content and event.content.parts) or []:
                if part.function_call:
                    print(f"  [{event.author} calls {part.function_call.name} {part.function_call.args}]")
                elif part.text:
                    print(f"{event.author}: {part.text}")


if __name__ == "__main__":
    asyncio.run(main())
