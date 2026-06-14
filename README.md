# Cloud-Native DevSecOps Pipeline

A portfolio-ready starter project that demonstrates a modern DevSecOps delivery path:

- FastAPI application with automated tests
- Docker image build
- Terraform infrastructure as code for AWS ECS/Fargate
- GitHub Actions CI with linting, tests, Terraform validation, and security scanning
- GitHub Actions deployment workflow using AWS OIDC
- Optional Kubernetes manifests for local or cluster-based demos

## Architecture

```mermaid
flowchart LR
    developer["Developer"] --> github["GitHub Repository"]
    github --> ci["CI Workflow"]
    ci --> tests["Lint + Tests"]
    ci --> scans["Security Scans"]
    ci --> docker["Docker Build"]
    github --> deploy["Deploy Workflow"]
    deploy --> ecr["Amazon ECR"]
    deploy --> tf["Terraform"]
    tf --> ecs["Amazon ECS Fargate"]
    ecs --> app["FastAPI Service"]
```

## Project Structure

```text
.
├── .github/workflows/      # CI and deployment automation
├── docs/                   # Setup and DevSecOps notes
├── infra/terraform/        # AWS infrastructure as code
├── k8s/                    # Optional Kubernetes manifests
├── src/devsecops_demo/     # FastAPI application
├── tests/                  # Automated tests
├── Dockerfile
├── docker-compose.yml
└── pyproject.toml
```

## Local Development

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
uvicorn devsecops_demo.main:app --reload
```

Open `http://127.0.0.1:8000/health`.

## Run Tests

```bash
pytest
ruff check .
```

## Run with Docker

```bash
docker compose up --build
```

## Deploy Overview

1. Create an AWS account and an IAM role trusted by GitHub OIDC.
2. Add these GitHub repository variables:
   - `AWS_REGION`
   - `AWS_ROLE_ARN`
3. Run the `Deploy to AWS` GitHub Actions workflow.

See [docs/deployment.md](docs/deployment.md) for details.

## Security Controls Demonstrated

- Dependency review-ready Python project metadata
- Static lint checks with Ruff
- Terraform validation and formatting checks
- Terraform security scanning with Checkov
- Container and filesystem scanning with Trivy
- Least-privilege ECS task roles as Terraform code
- GitHub Actions OIDC for cloud auth without long-lived AWS keys

