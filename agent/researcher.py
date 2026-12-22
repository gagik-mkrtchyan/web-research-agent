import ollama

from scraper.parser import fetch_page
from agent.prompt import SYSTEM_PROMPT


TOOLS = [{
    "type": "function",
    "function": {
        "name": "fetch_page",
        "description": "Fetch website content and links.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Full website URL"
                }
            },
            "required": ["url"]
        }
    }
}]


def run_research(url, model, max_steps=8):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": f"Find contact information on {url}"
        }
    ]

    for step in range(max_steps):

        response = ollama.chat(
            model=model,
            messages=messages,
            tools=TOOLS
        )

        messages.append(response.message)

        if not response.message.tool_calls:
            return response.message.content

        for tool_call in response.message.tool_calls:

            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"Executing: {tool_name}")
            print(f"Arguments: {arguments}")

            if tool_name == "fetch_page":

                result = fetch_page(**arguments)

            else:

                result = "Unknown tool"

            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": str(result)
            })

    return "Maximum tool execution steps reached."