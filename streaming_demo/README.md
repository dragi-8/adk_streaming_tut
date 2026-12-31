# ADK Streaming Demo

A small, runnable example of streaming agent output with Google's Agent Development Kit (ADK). The agent uses LiteLLM with DeepSeek and includes a sample weather tool to demonstrate progress updates while a request is being handled.

## What you'll learn

- How to create an ADK agent backed by a LiteLLM model.
- How to stream intermediate tool updates and the final result.
- How to run an agent through ADK's runner with server-sent events (SSE).
- How to register an agent callback.

The weather tool is a demonstration and returns sample data; it is not connected to a live weather provider.

## Project layout

```text
streaming_demo/
├── README.md
├── requirements.txt
├── runner.py
└── streaming_agent/
    ├── __init__.py
    ├── agent.py
    └── .gitignore
```

Local credentials, ADK session data, and Python cache files are intentionally excluded from the repository.

## Requirements

- Python 3.10 or later
- A DeepSeek API key

Install the dependencies in a virtual environment:

```bash
python -m venv .venv
```

Activate the environment, then install the packages:

```bash
python -m pip install -r requirements.txt
```

## Configure credentials

Set `DEEPSEEK_API_KEY` in the environment where you will run the demo. Do not paste a real key into source code, a README, or a committed `.env` file.

PowerShell:

```powershell
$env:DEEPSEEK_API_KEY = "your-api-key"
```

macOS or Linux:

```bash
export DEEPSEEK_API_KEY="your-api-key"
```

If a key has ever been committed or shared, revoke it with the provider and create a replacement.

## Run

From the `streaming_demo` directory:

```bash
python runner.py
```

The runner sends a sample request to the agent and displays streamed progress and response output. Model access requires a valid API key and may incur provider charges.

## Customize

- Change the sample prompt in `runner.py`.
- Update the agent's instructions and model settings in `streaming_agent/agent.py`.
- Replace the sample weather tool with an implementation backed by a service you trust.

This project is an educational example, not a production-ready service. Before deploying a derivative, review provider usage, error handling, privacy requirements, and applicable costs.
