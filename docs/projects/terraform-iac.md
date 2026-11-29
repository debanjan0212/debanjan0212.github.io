# AWS EKS baselines

**Terraform that builds a dev Amazon EKS cluster in `ap-southeast-1`, in two versions.** Pick one folder and work only
inside it.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/Terraform_IaC){ .md-button }

| Baseline | What you get |
|---|---|
| `Terraform AWS_Basic` | VPC over 3 AZs, EKS 1.33, two node groups (3 × t3.medium), six IRSA roles, and the core controllers by Helm: load balancer controller, EBS and EFS CSI, cert-manager, External Secrets, metrics-server, Karpenter, ingress-nginx, Kong |
| `Terraform AWS_HELM` | The same on 13 × m5.xlarge, plus EBS, EFS and S3 storage, Prometheus, Grafana, Loki, Jenkins and Argo CD |

The [README](https://github.com/debanjan0212/Terraform_IaC#readme) lists every resource, setting and pinned version,
taken from the code.

## Run it

You need an AWS account, AWS CLI v2, Terraform 1.6+ and kubectl.

```bash
cd "Terraform AWS_Basic/environments/dev"
# set your state bucket and lock table in 01-backend.tf first
# AWS_Basic will not plan with Karpenter on as shipped: set enable_karpenter = false (README, "Known gaps")
terraform init
terraform plan
terraform apply
aws eks update-kubeconfig --name esign-terraform-dev --region ap-southeast-1
```

Tear down with `terraform destroy` from the same folder.

!!! warning "Before any apply"
    The HELM baseline writes default admin passwords for Jenkins, Grafana and Kong's Postgres into the code, and the
    EKS API is public with no CIDR allow-list. The repository's
    [SECURITY.md](https://github.com/debanjan0212/Terraform_IaC/blob/main/SECURITY.md) lists these and the other known
    gaps.

## Cost

About **$160–220+ a month** at 2 × t3.medium; more at the code's default node counts. See [Cost](../cost.md).
