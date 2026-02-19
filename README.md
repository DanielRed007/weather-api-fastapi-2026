# Weather API

A REST API for learning purposes, fully built on Python with FastAPI following Clean Architecture principles. Powered by [Open-Meteo](https://open-meteo.com/) (free, no API key required).

## Prerequisites

- Python 3.12+
- pip

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/weather-api-fastapi-2026.git
cd weather-api-fastapi-2026
```

### 2. Create a virtual environment

A virtual environment **must** be created inside the project folder before installing dependencies.

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate

# Windows (CMD)
python -m venv .venv
.venv\Scripts\activate.bat

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment (optional)

```bash
cp .env.example .env
# Edit .env if you need to change default settings
```

## Running the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/weather?city=London` | Get current weather for a city |
| GET | `/api/v1/weather/compare?city1=London&city2=Paris` | Compare weather between two cities |

## Running Tests

```bash
pytest
```

## Linting & Formatting

```bash
ruff check .
ruff format .
```

## Project Structure (Clean Architecture)

```
app/
├── main.py                    # FastAPI entry point
├── config.py                  # Environment settings
├── domain/                    # Entities — innermost layer (no dependencies)
│   ├── entities/
│   └── exceptions.py
├── application/               # Use cases & interfaces
│   ├── interfaces/
│   └── use_cases/
├── adapters/                  # Routers, schemas, repositories
│   ├── routers/
│   ├── schemas/
│   └── repositories/
├── infrastructure/            # HTTP client, dependency injection
└── utils/
tests/
├── unit/
├── integration/
└── e2e/
```

## License

MIT
