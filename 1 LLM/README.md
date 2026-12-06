# 1 LLM

A simple terminal chatbot built with the Gemini API (`google-genai` SDK). This is the starting point of the repo: talk to an LLM, keep the conversation memory, and control the reply style with a system instruction.

## What I Learned Here

- Creating a Gemini client with an API key
- Keeping conversation memory using a `history` list
- Using a system instruction to control the model's behavior (plain text only, no Markdown)
- Setting generation config like `temperature`
- Calling the model with `client.interactions.create(...)`

## How It Works

1. The program starts a loop and asks for input with `You:`
2. The user message is appended to `history` as a `user_input` entry
3. The full `history` is sent to the model along with the system instruction
4. The reply (`interaction.output_text`) is printed
5. The reply is appended to `history` as a `model_output` entry, so the next question has full context
6. Typing `exit` ends the chat

## Project Structure

```
1 LLM/
├── index.py
├── requirements.txt
└── .gitignore
```

## Setup

1. Go into the folder

   ```bash
   cd "1 LLM"
   ```

2. Create and activate a virtual environment

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in this folder

   ```env
   API_KEY=your_gemini_api_key
   ```

5. Run

   ```bash
   python index.py
   ```

## Environment Variables

| Variable | Description |
| --- | --- |
| `API_KEY` | Gemini API key from Google AI Studio |

## Key Settings Used

| Setting | Value | Why |
| --- | --- | --- |
| `temperature` | `1.0` | More natural and varied replies |
| `store` | `False` | Conversation is not stored on the server, memory is handled by `history` locally |
| `system_instruction` | Plain text only | No Markdown, headings, bullets, bold or code blocks in replies |

## Notes

- The model name is currently hardcoded in `index.py`. It can be moved to the `.env` file as `MODEL` later.
- Never commit your `.env` file. It is already listed in `.gitignore`.