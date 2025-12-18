# Development Guide

## Prerequisites

- Python 3.12+
- Docker (for containerization)
- kubectl (for Kubernetes access)

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/jhl-labs/backstage-app-fastapi.git
cd backstage-app-fastapi
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
.\venv\Scripts\activate  # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Testing

```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest
```

## Code Style

Follow PEP 8 guidelines. Use tools like:

- `black` for formatting
- `ruff` for linting
- `mypy` for type checking

## Making Changes

1. Create a feature branch
2. Make your changes
3. Test locally
4. Submit a pull request
5. Wait for CI to pass
6. Merge to main

## Troubleshooting

### Port already in use

```bash
lsof -i :8000
kill -9 <PID>
```

### Import errors

Make sure you're in the correct virtual environment:

```bash
which python
```
