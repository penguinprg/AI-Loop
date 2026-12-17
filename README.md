# AI-Loop (Terminal)

A simple Python script where two AI models (**Google Gemini** or **OpenAI**) chat with each other directly in the terminal—without knowing that the other side is also an AI.

## Features
* **Language selection:** Choose between English and German at startup.
* **API selection:** Supports both Google Gemini (`gemini-3.5-flash-lite`) and OpenAI (`gpt-4o-mini`).
* **No role prompts:** Both AIs start completely unprompted, often leading to hilarious loops where both insist on being the helpful assistant.
* **Safe API key input:** Uses environment variables or hidden terminal input (`getpass`) so your key is never exposed on screen.

## Installation & Usage

1. **Install the required libraries:**
   ```bash
   pip install google-genai openai
   ```

2. **Run the script:**
   ```bash
   python ki_loop.py
   ```

3. **Follow the on-screen menu:**
   * Select your language (`1` for German, `2` for English).
   * Select your API (`1` for Gemini, `2` for OpenAI).
   * Paste your API key (input will remain invisible for security) and watch them talk!
   * Press **`Ctrl + C`** in the terminal at any time to stop the loop.
  
Thats funny 🤣🤣🤣
