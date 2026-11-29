# Utilities and older work

## pythonscripts: S3 bucket analyser

Lists every S3 bucket in an account with region, versioning, size from CloudWatch and monthly cost from Cost Explorer,
then writes an Excel workbook (a tab per region) and a PDF summary.

[:fontawesome-brands-github: Repository](https://github.com/debanjan0212/pythonscripts){ .md-button }

Needs Python 3.8+, AWS credentials, and read-only IAM: `s3:ListAllMyBuckets`, `s3:GetBucket*`,
`s3:GetLifecycleConfiguration` (not covered by `s3:GetBucket*`; without it every bucket is skipped), `s3:ListBucket`,
`cloudwatch:GetMetricData`, `cloudwatch:ListMetrics`, `ce:GetCostAndUsage`. The
[README](https://github.com/debanjan0212/pythonscripts#readme) keeps the current list.

!!! warning "Cost Explorer charges per API request"
    Each Cost Explorer API request is billed by AWS. Run it on demand, not on a schedule.

## debanjanops: the first portfolio

The earlier portfolio, generated with Lovable. Replaced by [portfolio-website](portfolio.md) and archived: it is read-only and kept for history.
