# Project Rules & Guidelines

## Project Overview
- **Name:** Weather API
- **Description:** A REST API for learning purposes, fully built on Python
- **Framework:** FastAPI
- **Python Version:** 3.12+

## Tech Stack
- **Web Framework:** FastAPI
- **Server:** Uvicorn
- **Testing:** pytest
- **Linter/Formatter:** Ruff
- **Type Checking:** mypy
<!-- TODO: add more as you install them (SQLAlchemy, httpx, pydantic, etc.) -->

## Architecture: Clean Architecture
This project follows **Clean Architecture** principles. Dependencies point inward — outer layers depend on inner layers, never the reverse.

### Layer Responsibilities
1. **Entities (Domain)** — Core business objects and rules. Pure Python classes with no framework dependencies. This layer knows nothing about FastAPI, databases, or external APIs.
2. **Use Cases (Application)** — Application-specific business logic. Orchestrates entities and defines the operations the system can perform. Depends only on the domain layer.
3. **Interface Adapters (Adapters)** — Converts data between the use cases and external agents (API, DB, third-party services). Routers, schemas, and repository implementations live here.
4. **Frameworks & Drivers (Infrastructure)** — FastAPI, database engines, HTTP clients, external APIs. The outermost layer — all framework-specific code stays here.

### Key Rules
- **Dependency Rule:** Inner layers must NEVER import from outer layers. Use abstractions (abstract base classes / protocols) to invert dependencies when needed.
- **Entities are framework-agnostic:** Domain models must not inherit from Pydantic `BaseModel` or any ORM base. Keep them as plain Python classes or dataclasses.
- **Use cases receive abstractions:** Services/use cases depend on repository interfaces (protocols), not concrete implementations.
- **Adapters bridge the gap:** Pydantic schemas in the adapters layer translate between domain entities and API request/response formats.

### Project Structure
Follow this layout convention:
```
app/
├── main.py                    # FastAPI app entry point & wiring
├── config.py                  # Settings and environment config
│
├── domain/                    # ENTITIES — innermost layer
│   ├── entities/              # Core business objects (plain classes/dataclasses)
│   └── exceptions.py          # Domain-specific exceptions
│
├── application/               # USE CASES — application business logic
│   ├── interfaces/            # Abstract repositories / ports (protocols)
│   └── use_cases/             # Use case implementations
│
├── adapters/                  # INTERFACE ADAPTERS
│   ├── routers/               # FastAPI route handlers
│   ├── schemas/               # Pydantic request/response models
│   └── repositories/          # Concrete repository implementations
│
├── infrastructure/            # FRAMEWORKS & DRIVERS
│   ├── database.py            # DB engine, sessions
│   ├── http_client.py         # External API clients
│   └── dependencies.py        # FastAPI dependency injection wiring
│
└── utils/                     # Shared utilities (logging, helpers)
tests/
├── conftest.py                # Shared fixtures
├── unit/                      # Unit tests (domain, use cases)
├── integration/               # Integration tests (repositories, APIs)
└── e2e/                       # End-to-end API tests
```

## Code Style & Conventions
- Use **snake_case** for functions, variables, and modules
- Use **PascalCase** for classes and Pydantic models
- Use **UPPER_SNAKE_CASE** for constants
- Add type hints to all function signatures
- Keep functions short and focused — one function, one responsibility (Single Responsibility Principle)
- Prefer explicit imports over wildcard imports
- Use `async def` for all route handlers
- Define abstractions using `typing.Protocol` or `abc.ABC` for dependency inversion
- Domain entities must use `dataclasses` or plain classes — never Pydantic or ORM bases

## API Design Guidelines
- Follow RESTful conventions: proper HTTP methods and status codes
- All responses must use Pydantic models for serialization
- Use consistent error response format:
  ```json
  { "detail": "Error description" }
  ```
- Use path parameters for resource identifiers, query parameters for filtering
- Version the API via URL prefix: `/api/v1/...`
- Document endpoints with FastAPI docstrings (auto-generates OpenAPI docs)

## Testing Guidelines
- Use **pytest** with **httpx.AsyncClient** for API tests
- Name test files `test_<module>.py` and test functions `test_<behavior>`
- Write tests for: happy path, edge cases, and error responses
- Use fixtures in `conftest.py` for reusable setup (test client, mock data)
- Aim for meaningful coverage — don't test framework internals

## Git Conventions
- **Branch naming:** `feature/<name>`, `fix/<name>`, `chore/<name>`
- **Commit messages:** imperative mood, concise (e.g., "Add weather endpoint")
- Do not commit `.env`, secrets, or API keys
- Keep commits atomic — one logical change per commit

## Environment & Secrets
- Use a `.env` file for local configuration (never commit it)
- Access env vars through a Pydantic `Settings` class with `pydantic-settings`
- Required env vars: <!-- TODO: list your env vars here -->
  - `API_KEY` — external weather service API key
  - `DATABASE_URL` — database connection string (if applicable)

## Common Commands
```bash
# Create and activate virtual environment (MUST be done first)
python3 -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate.bat  # Windows CMD
# .venv\Scripts\Activate.ps1  # Windows PowerShell

# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn app.main:app --reload

# Run tests
pytest

# Run linter
ruff check .

# Run formatter
ruff format .

# Run type checker
mypy app/
```

## Rules for the AI Agent
- Always read existing code before modifying it
- Follow the patterns and conventions already established in the codebase
- Do not create files unless necessary — prefer editing existing ones
- Do not add unnecessary abstractions or over-engineer solutions
- Run tests after making changes when applicable
- Never commit secrets or sensitive data
- Ask for clarification when requirements are ambiguous
