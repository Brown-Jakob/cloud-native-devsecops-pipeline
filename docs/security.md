# Security Notes

This repository is designed to show security controls throughout the delivery lifecycle.

## CI Security Checks

- Ruff catches common Python quality issues.
- Pytest validates application behavior before packaging.
- Terraform formatting and validation catch infrastructure drift early.
- Checkov scans Terraform for insecure cloud configuration.
- Trivy scans the repository and container image for known vulnerabilities.

## Cloud Security Defaults

- GitHub Actions uses OIDC instead of static AWS access keys.
- The ECS task has a dedicated task role and execution role.
- Container logs are sent to CloudWatch.
- The ECR repository has image scanning enabled.

## Suggested Next Controls

- Add branch protection for `main`.
- Require CI before merge.
- Add SAST with CodeQL.
- Add Dependabot for Python, Docker, and GitHub Actions.
- Add an SBOM step with Syft.
- Sign container images with Cosign.

