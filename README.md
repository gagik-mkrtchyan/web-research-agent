# Web Research Agent

An autonomous AI-powered web research agent built with Python and [Ollama](https://ollama.com/).

The agent visits websites, follows relevant internal links, and extracts publicly available contact information such as phone numbers, email addresses, and physical addresses.

It runs entirely from the command line and allows users to select, download, list, inspect, and remove local Ollama models.

## Features

- **Autonomous web research:** Uses an LLM to decide which website pages to inspect.
- **Contact information extraction:** Finds phone numbers, email addresses, and physical addresses.
- **Website navigation:** Extracts and follows relevant internal links.
- **Local AI models:** Runs models through Ollama without requiring a cloud AI API.
- **Model management:** Pull, list, inspect, and remove Ollama models from the terminal.
- **Configurable research:** Select an AI model and maximum research steps.
- **Source references:** Reports the URLs where contact information was found.
- **Command-line interface:** No notebook or manual Python source changes required.

## Project Structure

```text
web-research-agent/
│
├── agent/
│   ├── __init__.py
│   ├── prompts.py
│   └── researcher.py
│
├── scraper/
│   ├── __init__.py
│   ├── downloader.py
│   └── parser.py
│
├── cli/
│   ├── __init__.py
│   └── commands.py
│
├── config.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- Ollama installed
- An Ollama model that supports tool calling
- Internet connection for accessing public websites and downloading models

## Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd web-research-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and start Ollama

Download Ollama from:

https://ollama.com/download

Start the Ollama service if it is not already running:

```bash
ollama serve
```

Keep the service running in a separate terminal.

## Model Management

The application supports managing local Ollama models directly from the CLI.

### List installed models

```bash
python main.py models list
```

### Download a model

```bash
python main.py models pull qwen3:8b
```

You can also download other compatible models:

```bash
python main.py models pull deepseek-r1:latest
```

### Inspect a model

```bash
python main.py models show qwen3:8b
```

### Remove a model

```bash
python main.py models remove qwen3:8b
```

Model availability and hardware requirements depend on the model selected.

Browse available models:

https://ollama.com/library

## Usage

### Basic website research

```bash
python main.py research https://nairimed.com/hy --model qwen3:8b
```

### Select a different model

```bash
python main.py research https://nairimed.com/hy --model deepseek-r1:latest
```

### Configure research steps

```bash
python main.py research https://nairimed.com/hy \
    --model qwen3:8b \
    --max-steps 12
```

The maximum research steps control how many model/tool interaction cycles the agent can perform.

## Example Output

```text
Website: https://example.com
Model: qwen3:8b

Executing: fetch_page

FINAL RESULT:

Phone: +1 234 567 890
Email: contact@example.com
Address: Example Street, Example City
Source URL: https://example.com/contact
Confidence: High
```

*Example output only. Actual results depend on the information published by the website.*

## How It Works

The application uses several components:

1. **CLI:** Receives the website URL, model selection, and research settings.
2. **Researcher:** Communicates with the selected Ollama model and manages tool calls.
3. **Scraper:** Downloads HTML pages and extracts text and internal links.
4. **Parser:** Removes unwanted HTML content and prepares page information.
5. **AI model:** Analyzes the available information and decides which pages to inspect next.
6. **Final response:** Returns contact details with their source URLs.

## Configuration

Default settings are defined in `config.py`.

You can configure:

- Default Ollama model
- HTTP request timeout
- Maximum research steps
- Maximum page content length
- Maximum number of extracted links

## Limitations

- The agent primarily extracts information available in publicly accessible HTML.
- Websites that rely heavily on JavaScript may require a browser-based scraper.
- Some websites may block automated requests.
- Contact information may be incomplete or unavailable.
- LLM-generated results should be checked against their source URLs.
- The agent follows internal links from the supplied website; it is not a general-purpose search engine.

## Responsible Use

Use this tool responsibly.

- Respect website terms of service and robots.txt.
- Follow reasonable request rates.
- Do not bypass authentication, CAPTCHAs, or access restrictions.
- Collect and process publicly available information in accordance with applicable privacy laws.

## Future Improvements

Planned enhancements:

- JSON and CSV export
- Automated phone and email extraction
- Multiple website research
- Improved URL discovery
- JavaScript-rendered website support
- Research history and logging
- Structured output validation
- Duplicate contact detection

## License

This project is licensed under the MIT License.