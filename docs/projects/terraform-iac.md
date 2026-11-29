# AWS EKS baselines

**Two starting points for EKS on AWS in Terraform.** Pick one and work entirely inside it.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/Terraform_IaC){ .md-button }

| Baseline | What you get |
|---|---|
| `Terraform AWS_Basic` | VPC, EKS and the core add-ons; no Helm |
| `Terraform AWS_HELM` | The above plus a Helm-based platform structure with extra add-ons |

## Run it

You need an AWS account, AWS CLI v2, Terraform 1.8+, kubectl 1.28+, and Helm 3.12+ for the Helm baseline.

```bash
# 1. create an S3 bucket and DynamoDB table for remote state, then set them in environments/dev/01-backend.tf
cd "Terraform AWS_Basic/environments/dev"
terraform init
terraform plan  -var-file=terraform.tfvars
terraform apply -var-file=terraform.tfvars
aws eks update-kubeconfig --name <cluster_name> --region <region>
```

Tear down with `terraform destroy -var-file=terraform.tfvars` from the same folder.

## Cost

About **$160–220+ a month** for the dev baseline in ap-southeast-1: EKS control plane about $74, 2 × t3.medium about
$60–70, EBS about $5–10, load balancer about $20–30 plus usage, CloudWatch about $5–15. See [Cost](../cost.md).
