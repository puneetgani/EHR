# Health Agent System

[![Python](https://img.shields.io/badge/python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)

A multi-agent health assistant built with Google’s Agent Development Kit (ADK). A coordinator routes questions to nutrition, fitness, medical, and mental-wellness sub-agents.

## Overview

The root agent in `health_agent/agent.py` uses Gemini (default model `gemini-2.0-flash`, overridable with `ROOT_AGENT_MODEL`) and delegates to specialized sub-agents. Prompts live next to each agent. This is a software prototype for general information only.

## Features

- Coordinator agent plus four domain sub-agents
- Run via `python -m health_agent`, the ADK CLI, or `run_health_agent.py`
- `setup_api_key.py` writes `GOOGLE_API_KEY` into a local `.env`
- `test_health_agent.py` for a basic smoke test

## Tech stack

Python, `google-adk`, `google-generativeai`, `python-dotenv`. The default LLM is Gemini 2.0 Flash.

## Project structure

```
.
├── run_health_agent.py      # Wrapper around `adk run health_agent`
├── setup_api_key.py
├── test_health_agent.py
├── requirements.txt
└── health_agent/
    ├── agent.py             # Root agent
    ├── __main__.py
    ├── tools.py
    ├── prompts.py
    └── sub_agents/
        ├── medical/
        ├── mental/
        ├── fitness/
        └── nutrition/
```

## Setup

**Prerequisites:** Python 3 and a Google AI / Gemini API key.

```bash
git clone https://github.com/puneetgani/EHR.git
cd EHR
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python setup_api_key.py
```

Or create `.env` yourself:

```bash
GOOGLE_API_KEY=your_google_api_key_here
# Optional:
ROOT_AGENT_MODEL=gemini-2.0-flash
```

## Usage

```bash
python -m health_agent
# or
adk run health_agent
# or
python run_health_agent.py

python test_health_agent.py
```

## Data & models

Credentials and any patient or clinical records are not included. You must supply your own `GOOGLE_API_KEY`. No local medical datasets are shipped with this repo.

## Disclaimer

This project is for education and demonstration only. It is **not** a medical device and is **not for clinical use**. It does not provide professional medical advice. Consult a qualified clinician for health decisions.


Created by [Puneet Gani](https://github.com/puneetgani).
