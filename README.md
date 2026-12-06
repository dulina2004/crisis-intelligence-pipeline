# Crisis Intelligence Pipeline

A Python project for exploring prompt engineering workflows across multiple LLM providers. It includes reusable utilities for prompt rendering, model routing, token estimation, structured JSON extraction, logging, and data processing for crisis-response scenarios.

## Features

- Prompt templates with versioned prompt specifications
- Gemini, Groq, and OpenAI model support
- Configurable provider and model routing
- JSON and Pydantic-based structured output handling
- Token counting and context guard utilities
- CSV logging and Excel export
- Jupyter notebook-based experimentation
- Offline unit tests

## Requirements

- Python 3.11 or later
- One supported LLM provider account, if live model calls are needed

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the project:

```bash
python -m pip install -e .
```

Copy the environment template:

```powershell
Copy-Item .env.sample .env
```

On macOS or Linux:

```bash
cp .env.sample .env
```

Add the API keys for the providers you intend to use.

## Running the Notebook

Start Jupyter from the project root:

```bash
jupyter notebook
```

Open `notebooks/05_mini_project_0.ipynb`, select the `.venv` Python kernel, and run the setup and experiment cells.

## Configuration

Provider and retry settings are managed in `config/config.yaml`. Model identifiers and tiers are defined in `config/models.yaml`.

Set the provider in the notebook or application code:

```python
PROVIDER = "groq"
# or
PROVIDER = "google"
```

## Project Structure

| Path | Purpose |
|---|---|
| `config/` | Provider, model, and retry configuration |
| `utils/` | LLM client, prompts, routing, token, JSON, logging, and file utilities |
| `notebooks/` | Jupyter notebooks for LLM experiments |
| `data/` | Messages, scenarios, incidents, news, and reference documents |
| `tests/` | Offline unit tests |
| `logs/` | Generated experiment logs |
| `output/` | Generated reports |

## Testing

Run the offline test suite from the project root:

```bash
python -m unittest discover -s tests -v
```
