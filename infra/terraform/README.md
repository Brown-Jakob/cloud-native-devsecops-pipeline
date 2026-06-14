# Terraform Infrastructure

This Terraform project creates:

- ECR repository
- ECS cluster
- ECS task definition
- ECS service on Fargate
- CloudWatch log group
- IAM roles for ECS task execution
- Security group using the default VPC

This is intentionally compact for a portfolio starter. For production, replace default VPC usage with a dedicated VPC, private subnets, NAT gateways, an Application Load Balancer, ACM, and Route 53.

## Commands

```bash
terraform init
terraform fmt -recursive
terraform validate
terraform plan
terraform apply
```

