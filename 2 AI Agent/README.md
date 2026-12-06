# 2 AI Agent

A terminal AI agent built with the Gemini API where the model decides when to call a tool. Instead of only replying with text, the model can ask the program to run a Python function and then use the result to answer.

## What I Learned Here

- What tool calling (function calling) is and why agents need it
- Describing a function to the model using a JSON schema (`name`, `description`, `parameters`, `required`)
- Mapping tool names to real Python functions with a dictionary (`availableTool`)
- Running an agent loop: call the model, run the requested tools, send results back, repeat until no more tool calls
- Calling an external API (WeatherAPI) from a tool
- Using a low temperature (`0`) so tool usage stays consistent

## Available Tools

| Tool | Input | What it does |
| --- | --- | --- |
| `getWeather` | `city` | Fetches current temperature, condition, wind speed and humidity using WeatherAPI |
| `sum_of_two_number` | `num1`, `num2` | Returns the sum of two numbers |
| `check_prime_number` | `num` | Tells whether the number is prime or not |

## How It Works

1. The program starts a loop and asks for input with `User:`
2. The user message is appended to `history` as a `user_input` entry
3. `create_interaction()` sends `history`, the system instruction and the `tools` list to the model
4. The program checks the response steps for any `function_call`
5. If there is none, the loop stops and the final answer is printed
6. If there is one, the steps are added to `history`, the matching function is picked from `availableTool` and run with the arguments, and the result is added to `history` as a `function_result`
7. The model is called again with the updated `history`, and steps 4 to 7 repeat until the model gives its final answer
8. The final answer is saved as a `model_output` entry and printed
9. Typing `exit` ends the chat

## Project Structure

```
2 AI Agent/
├── index.py
├── requirements.txt
└── .gitignore
```

## Setup

1. Go into the folder

   ```bash
   cd "2 AI Agent"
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
   WEATHER_API_KEY=your_weather_api_key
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
| `WEATHER_API_KEY` | API key from [weatherapi.com](https://www.weatherapi.com/) |
| `MODEL` | Gemini model name to use |

## Example Prompts

```
User: What is the weather in Mumbai?
User: What is 25 plus 17?
User: Is 97 a prime number?
```

## Adding a New Tool

1. Write the Python function (it receives the arguments as a dictionary)
2. Create its tool definition (JSON schema) with a clear description
3. Add it to the `availableTool` dictionary
4. Add the definition to the `tools` list

## Notes

- The main loop is wrapped in `try/except`, so any error is printed as `Error: ...`.
- Tool descriptions matter a lot: the model decides which tool to call based on them.
- Never commit your `.env` file. It is already listed in `.gitignore`.