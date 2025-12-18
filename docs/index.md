# FastAPI Example Service

Welcome to the FastAPI Example Service documentation.

## Overview

This is an example FastAPI microservice demonstrating full Backstage integration including:

- **GitHub Actions** - CI/CD pipeline for testing and building
- **ArgoCD** - GitOps deployment to Kubernetes
- **TechDocs** - This documentation you're reading
- **Kubernetes** - Deployment manifests with health checks
- **Prometheus** - Metrics integration

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn main:app --reload

# Access the API docs
open http://localhost:8000/docs
```

### Docker

```bash
# Build the image
docker build -t backstage-app-fastapi .

# Run the container
docker run -p 8000:8000 backstage-app-fastapi
```

## Architecture

```
┌─────────────────┐     ┌─────────────────┐
│   Client        │────▶│   Ingress       │
└─────────────────┘     └────────┬────────┘
                                 │
                        ┌────────▼────────┐
                        │   Service       │
                        └────────┬────────┘
                                 │
                   ┌─────────────┴─────────────┐
                   │                           │
          ┌────────▼────────┐        ┌────────▼────────┐
          │   Pod 1         │        │   Pod 2         │
          │   FastAPI       │        │   FastAPI       │
          └─────────────────┘        └─────────────────┘
```

## Links

- [GitHub Repository](https://github.com/jhl-labs/backstage-app-fastapi)
- [ArgoCD Application](https://argocd.euno.work/applications/backstage-app-fastapi)
- [API Documentation](https://fastapi.apps.euno.work/docs)
