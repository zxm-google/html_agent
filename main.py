from html_agent import html_agent
from google.adk.runners import Runner, InMemorySessionService
import asyncio

async def main():
    session_service = InMemorySessionService()
    # The Runner requires an app_name in addition to the agent and session_service.
    runtime = Runner(
        app_name="html_agent_demo",
        agent=html_agent,
        session_service=session_service
    )
    session = runtime.start_session()
    print("Agent: Hello! I'm an HTML-generating agent. How can I help you today?")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        response = await session.send_message_async(message=user_input)

        # Check if the response is a string or a more complex object
        if hasattr(response, 'text'):
            print(f"Agent: {response.text}")
            # Save the generated HTML to a file if it looks like HTML
            if "<html" in response.text.lower():
                with open("index.html", "w") as f:
                    f.write(response.text)
                print("\nAgent: I've saved the HTML to index.html.")
        else:
            print(f"Agent: {response}")

if __name__ == "__main__":
    asyncio.run(main())
