# Deployment Guide

This project deploys to AWS ECS/Fargate with Terraform and GitHub Actions.

## Prerequisites

- AWS account
- Terraform state backend strategy
- GitHub repository
- GitHub Actions OIDC role in AWS

## GitHub Repository Variables

Set these under repository settings:

| Variable | Example |
| --- | --- |
| `AWS_REGION` | `us-east-1` |
| `AWS_ROLE_ARN` | `arn:aws:iam::123456789012:role/github-actions-devsecops-demo` |

## First Deploy

Run the `Deploy to AWS` workflow from GitHub Actions.

The workflow:

1. Authenticates to AWS through GitHub OIDC.
2. Creates the ECR repository if needed.
3. Builds and pushes the application image.
4. Applies the rest of the ECS/Fargate infrastructure.

## Production Hardening Ideas

- Add a remote Terraform backend with state locking.
- Put ECS behind an Application Load Balancer.
- Add HTTPS with ACM and Route 53.
- Replace default VPC usage with a dedicated VPC module.
- Add CodeQL and dependency review.
- Export security scan results to GitHub Advanced Security.

