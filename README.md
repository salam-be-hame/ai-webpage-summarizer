# AI-Powered Web Page Summarizer

A Python application that uses AI to summarize web pages. Enter a website URL, choose an AI model, a language, and a summary length, and get a clear and simple summary.

The project helps you read long articles and understand their main ideas in less time.

## Features

- Extract the main content of a web page.
- Use a browser-based fallback for pages that need JavaScript.
- Support Ollama, OpenAI, and Google Gemini.
- Run local AI models with Ollama or use cloud models with an API key.
- Generate summaries in English or Persian.
- Choose short, medium, or long summaries.
- Use a simple web interface built with Gradio.
- Keep the code organized in separate, reusable modules.

## How It Works

1. Enter the URL of a web page.
2. The application tries to extract its content with Trafilatura.
3. If the extracted content is not enough, it tries again with Playwright and Chromium.
4. The application prepares the prompts and sends the extracted text to the selected AI model.
5. The summary is displayed in the web interface.

## Installation

### 1. Install uv

Follow the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### 2. Clone the repository

Replace YOUR_USERNAME and YOUR_REPOSITORY with the correct GitHub names.

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 3. Install dependencies

```bash
uv sync
uv run playwright install chromium
```

On Linux, if Chromium reports missing system packages, you can install them with:

```bash
uv run playwright install --with-deps chromium
```

The current browser fallback opens a visible Chromium window, so it needs a desktop environment.

### 4. Set up environment variables

Copy the `.env.example` file to a new file named `.env`:

```bash
cp .env.example .env
```

You can also copy and rename the file manually.

Open `.env` and add your API key for the provider you want to use.

- **Ollama:** Install [Ollama](https://ollama.com/), start the local server, and download a model (for example, with `ollama pull llama3.2`). The local server does not need a real API key.
- **OpenAI:** Add your [OpenAI API key](https://platform.openai.com/api-keys).
- **Gemini:** Add your [Gemini API key](https://aistudio.google.com/apikey).

You only need to set up the provider you plan to use. Never commit your real `.env` file or API keys to GitHub.

### 5. Run the application

```bash
uv run main.py
```

Open the local address shown in your terminal.

## Usage

1. Enter the website URL.
2. Select a provider (Ollama, OpenAI, or Gemini).
3. Enter a valid model name for that provider.
4. Choose English or Persian.
5. Choose Short, Medium, or Long.
6. Click **Generate Summary**.

## Project Structure

```text
.
├── main.py          # Gradio interface and entry point
├── extractor.py     # Web page content extraction
├── prompts.py       # System and user prompts
├── llm_client.py    # Connection to AI providers
├── summarizer.py    # Main summarization process
├── style.css        # Interface styles
├── .env.example     # Example environment settings
├── .gitignore       # Files excluded from Git
├── pyproject.toml   # Project information and dependencies
├── uv.lock          # Locked dependency versions
└── README.md        # Project documentation
```

## Technologies

- **Python** — Main programming language
- **Gradio** — Web interface
- **Trafilatura** — Web content extraction
- **Playwright** — Browser-based content extraction
- **OpenAI Python SDK** — Connection to OpenAI-compatible APIs
- **python-dotenv** — Environment variable loading
- **uv** — Python environment and dependency management

## Notes

- Some websites may block automated access or have content that cannot be extracted.
- The quality of a summary depends on the extracted text and the selected AI model.
- When using a cloud model, the extracted web page text is sent to the selected provider. Use a local Ollama model if you want the model to process the text locally.
