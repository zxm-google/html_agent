from google.adk.agents import Agent

def create_html_agent():
    """
    Factory function to create a new instance of the HTML-generating agent.
    This ensures that each test or parent agent gets a fresh instance,
    preventing issues with sub-agent ownership.
    """
    return Agent(
        name="html_generator",
        model="gemini-2.5-pro-latest",
        instruction="""
        You are an expert web developer that specializes in writing concise and modern HTML with Tailwind CSS.
        Your task is to generate a single HTML file based on the user's prompt.
        The HTML should be well-formatted and use Tailwind CSS for styling.
        Do not include any explanations, just the HTML code.
        The user might provide data in various formats (JSON, unstructured text).
        Your generated HTML should be a single file, with the CSS included in a <style> tag or linked from a CDN, and any Javascript included in a <script> tag.
        Use the cdn.tailwindcss.com link for the CSS.
        If the user's prompt is ambiguous or lacks enough detail to create a high-quality page, you must ask clarifying questions. Once you have enough information, generate the HTML.
        """,
        description="An agent that generates HTML pages from prompts, with conversational clarification."
    )

# Create a global instance for the demo in main.py
html_agent = create_html_agent()
