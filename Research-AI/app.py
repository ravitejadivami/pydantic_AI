from pydantic_ai import Agent
import asyncio
import logfire
from dotenv import load_dotenv
from tools import web_search, duck_search, get_date_time

# Load .env
load_dotenv(override=True)

# Enable logfire monitoring
logfire.configure()
logfire.instrument_pydantic_ai()

# Model
model = "gemini-2.0-flash"

# Simple system prompt
SYSTEM_PROMPT = """
You are a research assistant.
Use web_search, duck_search, and get_date_time to answer questions.
Always provide clear, short summaries.
"""

# Create Agent
agent = Agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[web_search, duck_search, get_date_time]
)


async def main():
    print("=== Research Agent (Simple) ===")
    print("Type 'exit' to quit.\n")

    history = []

    while True:
        msg = input("You: ")

        if msg.lower().strip() in ["exit", "quit", "bye"]:
            print("Goodbye!")
            break

        if msg.strip() == "":
            continue

        try:
            result = await agent.run(msg, message_history=history)
            print("\nAI:", result.output, "\n")

            # Keep history small
            history = result.all_messages()

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    asyncio.run(main())
