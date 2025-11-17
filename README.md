# HTML Generating LLM Agent (Google ADK)

This project is an LLM agent that generates HTML pages from prompts. It uses the Google Agent Development Kit (ADK) and the Gemini 2.5 Pro model to create static HTML pages with Tailwind CSS for styling. The agent can ask clarifying questions if the prompt is ambiguous.

## Project Structure

-   `html_agent.py`: A library that defines the core HTML-generating agent.
-   `main.py`: An example of an interactive command-line interface to run the agent.
-   `requirements.txt`: Lists the required Python packages.

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    ```
2.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set your Google API key as an environment variable:
    ```bash
    export GOOGLE_API_KEY="YOUR_API_KEY"
    ```

## Usage (Demo)

You can run the interactive demo by executing the `main.py` file.

```bash
python main.py
```

The agent will prompt you for input. You can then describe the HTML page you want to create. If the agent needs more information, it will ask you clarifying questions. Once it has enough information, it will generate the HTML and save it to an `index.html` file.

To exit the agent, type `exit` or `quit`.
