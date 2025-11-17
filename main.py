from pydantic_ai import Agent
import asyncio
import os
import logfire
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv(override=True)

# Configure logging and tracing
logfire.configure()
logfire.instrument_pydantic_ai()

os.environ["GOOGLE_API_KEY"] = "AIzaSyCK3UbVqKKtsQMP8TMnvxPe7ZgsV-cKHiI"
# Choose your model
MODEL_NAME = "google-gla:gemini-2.5-flash"
# MODEL_NAME = "openai:gpt-4.1-nano"

# Initialize the agent
agent = Agent(MODEL_NAME)

# Small delay for environment setup
time.sleep(1)


async def main():
    print("\n Pydantic AI Chat Agent (type 'exit' or 'quit' to stop)\n")
    message_history = []

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit", "bye"]:
                print(" Goodbye!")
                break

            # Run the agent with message history
            response = await agent.run(user_input, message_history=message_history)
            print("Agent:", response.output)

            # Keep conversation context
            message_history = response.all_messages()

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue


if __name__ == "__main__":
    asyncio.run(main())