# Deployment

## Overview

This service is deployed to Kubernetes using ArgoCD for GitOps-style continuous deployment.

## CI/CD Pipeline

The GitHub Actions workflow handles:

1. **Test** - Runs on every push and PR
2. **Build** - Builds and pushes Docker image to Harbor
3. **Deploy** - Triggers ArgoCD sync

## Kubernetes Resources

### Deployment

- 2 replicas for high availability
- Resource limits: 500m CPU, 512Mi memory
- Health checks configured

### Service

- ClusterIP service on port 80
- Target port 8000

### Ingress

- Host: `fastapi.apps.euno.work`
- TLS enabled with cert-manager

## ArgoCD

The ArgoCD application watches the `k8s/` directory and automatically syncs changes.

### Manual Sync

```bash
argocd app sync backstage-app-fastapi
```

### Check Status

```bash
argocd app get backstage-app-fastapi
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| ENV | Environment name | production |
