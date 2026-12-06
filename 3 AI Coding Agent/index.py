from os import getenv
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()
from google import genai

API_KEY = getenv("API_KEY")
MODEL = getenv("MODEL")
client = genai.Client(api_key=API_KEY)

history = []


def make_directory(name: str) -> str:
    target = Path(name)
    target.mkdir(parents=True, exist_ok=True)
    return f"Created directory: {target}"


make_directory_tool = {
    "type": "function",
    "name": "make_directory",
    "description": "Create a new directory or nested directories at the given path.",
    "parameters": {
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Folder name or relative path, e.g. 'Uber', 'Ola', or 'project/src'.",
            }
        },
        "required": ["name"],
    },
}


def touch_file(filename: str) -> str:
    target = Path(filename)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.touch(exist_ok=True)
    return f"Created file: {target}"


touch_file_tool = {
    "type": "function",
    "name": "touch_file",
    "description": "Create an empty file if it does not already exist.",
    "parameters": {
        "type": "object",
        "properties": {
            "filename": {
                "type": "string",
                "description": "File path to create, e.g. 'notes.txt' or 'src/app.py'.",
            }
        },
        "required": ["filename"],
    },
}


def write_in_file(filename: str, content: str) -> str:
    target = Path(filename)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"Wrote content to: {target}"


write_in_file_tool = {
    "type": "function",
    "name": "write_in_file",
    "description": "Write or overwrite text content inside a file.",
    "parameters": {
        "type": "object",
        "properties": {
            "filename": {
                "type": "string",
                "description": "Target file path, e.g. 'index.html' or 'config.json'.",
            },
            "content": {
                "type": "string",
                "description": "Text content to write into the file.",
            },
        },
        "required": ["filename", "content"],
    },
}


availableTool = {
    "make_directory": make_directory,
    "touch_file": touch_file,
    "write_in_file": write_in_file,
}

tools = [make_directory_tool, touch_file_tool, write_in_file_tool]

SYSTEM_INSTRUCTION = """
You are a coding agent. Build a website based on the user's query.
1. Create a folder for the project using `make_directory`.
2. Create `index.html`, `style.css`, and `script.js` inside that folder using `touch_file`.
3. Write the code into each file using `write_in_file`, and link `style.css` and `script.js` properly in `index.html`.
4. Always write your final response in plain text only. Do not use Markdown formatting such as **bold**, # headings, backticks, or bullet symbols.
"""


def create_interaction():
    return client.interactions.create(
        model=MODEL,
        input=history,
        system_instruction=SYSTEM_INSTRUCTION,
        generation_config={"temperature": 0},
        tools=tools,
        store=False,
    )


def main():
    while True:
        userInput = input("User: ")

        if userInput.lower() == "exits":
            break

        history.append(
            {"type": "user_input", "content": [{"type": "text", "text": userInput}]}
        )

        interaction = create_interaction()

        while True:
            function_call = [
                step for step in interaction.steps if step.type == "function_call"
            ]

            if not function_call:
                break

            for step in interaction.steps:
                history.append(step.model_dump())

            for function_details in function_call:
                result = availableTool[function_details.name](
                    **function_details.arguments
                )

                history.append(
                    {
                        "type": "function_result",
                        "name": function_details.name,
                        "call_id": function_details.id,
                        "result": [{"type": "text", "text": str(result)}],
                    }
                )

            interaction = create_interaction()

        history.append(
            {
                "type": "model_output",
                "content": [{"type": "text", "text": interaction.output_text}],
            }
        )

        print("History: ", history)
        print("AI: ", interaction.output_text)


main()
