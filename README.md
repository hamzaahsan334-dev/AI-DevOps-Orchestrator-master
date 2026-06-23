# AI-DevOps-Orchestrator 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)

## Overview

AI-DevOps-Orchestrator is an autonomous DevOps orchestration engine built to route software delivery events through a crew of specialist AI agents. It accelerates PR reviews, CI failure diagnosis, incident response, infrastructure cost management, and security posture monitoring.

This repository includes a production-ready FastAPI webhook service, a LangGraph workflow, CrewAI agent definitions, deployment scaffolding, and integration tooling for GitHub, AWS, PagerDuty, and documentation.

## Why this matters

- Reduces manual DevOps toil and alert fatigue
- Automates PR reviews, CI diagnostics, and incident triage
- Provides a single webhook entrypoint for event-driven workflows
- Supports secure, inspectable audit logging for every decision
- Enables fast local development with SQLite fallback

## Key capabilities

- GitHub PR review automation with code analysis
- CI pipeline failure diagnosis and remediation guidance
- AWS infrastructure cost and utilization insights
- PagerDuty incident acknowledgement and escalation tooling
- Post-merge documentation and README updates
- Scheduled security posture audits and policy checks

## Quick Start

### Prerequisites

- Python 3.10 or higher
- GitHub Personal Access Token with repo permissions
- OpenAI API key
- Anthropic API key
- Optional: AWS credentials, PagerDuty API key, Slack webhook URL

### Install

```bash
git clone https://github.com/daniellopez882/AI-DevOps-Orchestrator.git
cd AI-DevOps-Orchestrator
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows PowerShell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Configure

```bash
copy .env.example .env
```

Edit `.env` and set the required values:

- `OPENAI_API_KEY`
- `ANTHROPIC_API_KEY`
- `GITHUB_TOKEN` (required for GitHub PR actions)
- `DATABASE_URL` (optional; local SQLite fallback will be used if not set)

### Run locally

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open the API docs at:

`http://localhost:8000/docs`

## Test webhook event

```bash
curl -X POST http://localhost:8000/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "trigger_type": "pr_opened",
    "repo": "your-org/your-repo",
    "branch": "main",
    "payload": {"pr_number": 42}
  }'
```

## Project structure

```text
AI-DevOps-Orchestrator/
├── main.py                 # FastAPI webhook API entrypoint
├── agent_graph.py          # LangGraph workflow and state machine
├── crew_agents.py          # CrewAI agent and tool setup
├── tools.py                # GitHub, AWS, PagerDuty, and security tools
├── tasks.py                # Agent task definitions and expected outputs
├── devops_agent_prompts.py # Prompt engineering and operational guardrails
├── llm_config.py           # OpenAI and Anthropic model configuration
├── database.py             # Audit logging and database initialization
├── .env.example            # Environment template
├── docker-compose.yml      # Container orchestration scaffold
├── requirements.txt        # Python dependency manifest
└── README.md               # Project documentation
```

## Architecture

```mermaid
graph TD
  A[Webhook Event] --> B[FastAPI API]
  B --> C[LangGraph Orchestrator]
  C --> D[CodeReviewAgent]
  C --> E[CIMonitorAgent]
  C --> F[InfraOptimizerAgent]
  C --> G[IncidentResponder]
  C --> H[DocumentationAgent]
  C --> I[SecurityAuditAgent]
```

## Supported triggers

| Trigger | Agent | Priority |
|---|---|---|
| `pr_opened` | CodeReviewAgent | P3 |
| `ci_failed` | CIMonitorAgent | P2 |
| `scheduled_infra` | InfraOptimizerAgent | P4 |
| `pagerduty` | IncidentResponder | P1 |
| `pr_merged` | DocumentationAgent | P3 |
| `scheduled_security` | SecurityAuditAgent | P4 |

## Deployment

### Docker

```bash
docker-compose up -d
```

### Environment variables

| Variable | Description | Required |
|---|---|---|
| `OPENAI_API_KEY` | OpenAI API key | ✅ |
| `ANTHROPIC_API_KEY` | Anthropic API key | ✅ |
| `GITHUB_TOKEN` | GitHub API token | ✅ |
| `AWS_ACCESS_KEY_ID` | AWS access key | ❌ |
| `AWS_SECRET_ACCESS_KEY` | AWS secret | ❌ |
| `AWS_DEFAULT_REGION` | AWS region | ❌ |
| `PAGERDUTY_API_KEY` | PagerDuty API key | ❌ |
| `SLACK_WEBHOOK_URL` | Slack notifications | ❌ |
| `DATABASE_URL` | Database connection string | ❌ |

## Notes

- Use `.env` for secrets, never commit credentials.
- Local development supports SQLite fallback via `devops_os.db`.
- The project is designed for rapid extension with more agents and integrations.

## Contributing

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Open a Pull Request

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
