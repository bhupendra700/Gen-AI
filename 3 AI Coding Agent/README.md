# 3 AI Coding Agent

An AI agent that builds a basic website from a user's prompt. The model plans the work and uses file-system tools to create the project folder and write the code into real files on your machine.

## What I Learned Here

- Giving an agent tools that change the real world (create folders, create files, write files)
- Using a detailed system instruction to make the agent follow a fixed workflow
- Using Python's `pathlib` for folders and files
- Passing tool arguments directly into functions with `**arguments`
- Running the same agent loop as the previous folder, but with file-system tools

## Available Tools

| Tool | Input | What it does |
| --- | --- | --- |
| `make_directory` | `name` | Creates a folder (nested folders are also created) |
| `touch_file` | `filename` | Creates an empty file if it does not exist (parent folders are created too) |
| `write_in_file` | `filename`, `content` | Writes or overwrites text content inside a file |

## How It Works

The system instruction tells the model to:

1. Create a folder for the project with `make_directory`
2. Create `index.html`, `style.css` and `script.js` inside it with `touch_file`
3. Write the code into each file with `write_in_file`, linking `style.css` and `script.js` in `index.html`
4. Give the final reply in plain text only

Flow of the program:

1. The user types a request (for example, a landing page for a taxi app) at `User:`
2. The request is added to `history` and the model is called with the tools
3. While the model keeps asking for tool calls, the program runs them, adds the results to `history` as `function_result` and calls the model again
4. When there are no more tool calls, the final answer is printed

## Project Structure

```
3 AI Coding Agent/
├── index.py
└── .gitignore
```

The generated website folder is created in the directory from where you run the script.

## Setup

1. Go into the folder

   ```bash
   cd "3 AI Coding Agent"
   ```

2. Create and activate a virtual environment

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

3. Install dependencies

   ```bash
   pip install google-genai python-dotenv
   ```

4. Create a `.env` file in this folder

   ```env
   API_KEY=your_gemini_api_key
   MODEL=your_model_name
   ```

5. Run

   ```bash
   python index.py
   ```

## Environment Variables

| Variable | Description |
| --- | --- |
| `API_KEY` | Gemini API key from Google AI Studio |
| `MODEL` | Gemini model name to use |

## Example Prompts

```
User: Build a landing page for a cab booking app like Uber
User: Make a simple to-do list website
User: Create a portfolio website for a web developer
```

## Output

For a prompt like the first one, the agent creates a project folder like this:

```
project-name/
├── index.html
├── style.css
└── script.js
```

Open `index.html` in a browser to see the result.

## Notes

- `write_in_file` overwrites existing files and the tools are not sandboxed, so run the agent in a folder where it is safe to create files.
- `history` is printed on every turn, which is useful for understanding how tool calls and results are stored. Remove that print once you are done learning.
- Never commit your `.env` file. It is already listed in `.gitignore`.