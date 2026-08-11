# Draven Agent AI — MVP

Draven Agent AI is the central brain for the Draven family of projects.

Vision
- Draven is a family of projects (Draven Finance, Draven Açaí, and future products).
- The Draven Agent AI is an orchestration platform for agents, models and tools.

This repository contains an MVP that runs entirely locally (R$0) using a MockModelProvider and SQLite.

Quickstart
1. Create virtualenv and activate:
   python -m venv .venv
   source .venv/bin/activate
2. Install dependencies:
   pip install -r requirements.txt
3. Copy .env.example to .env and edit if needed.
4. Run tests:
   pytest
5. Run demo CLI:
   python -m app.cli "Crie um plano para adicionar controle de cartão ao Draven Finance"
6. Run API:
   uvicorn app.api.main:app --reload

Structure
- app/: core implementation
- tests/: pytest tests

Notes
- Uses SQLite for persistence
- No external paid APIs are required
- Models are mocked via MockModelProvider
