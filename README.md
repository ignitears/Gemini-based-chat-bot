# GenAI Chatbot

A simple standalone chatbot application built with Python, [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter), and [Google GenAI SDK](https://pypi.org/project/google-genai/).

## Features

- **Modern UI**: Clean dark-mode interface using CustomTkinter.
- **Google Gemini**: Powered by Google's Gemini models (default: `gemini-2.5-flash`).
- **Context Awareness**: Loads a custom system prompt from `promt.json`.
- **Easy Setup**: Configure API key via environment variable or UI.

## Prerequisites

- Python 3.9+
- A Google Cloud Project with the Gemini API enabled.
- An API Key from [Google AI Studio](https://aistudio.google.com/).

## Installation

1.  **Clone the repository** (or download the files).

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

### 1. API Key
You can set your API key in two ways:

*   **Environment Variable**: Set `GOOGLE_API_KEY` in your system environment.
*   **UI Entry**: Paste your API key directly into the application window when running.

### 2. System Prompt
The chatbot loads its persona/instructions from `promt.json`. You can modify this file to change how the bot behaves.

## Usage

Run the `chat.py` script:

```bash
python chat.py
```

1.  If you haven't set the environment variable, paste your Google API Key in the top field and click **Init Client**.
2.  Once connected (status turns green), type your message in the bottom input field.
3.  Press **Enter** or click **Send**.

## Project Structure

- `chat.py`: Main application script.
- `promt.json`: Configuration file for the system prompt.
- `requirements.txt`: List of Python dependencies.
