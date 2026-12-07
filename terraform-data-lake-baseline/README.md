# Terraform baseline for an AWS data lake

Terraform setup for the base of a small data lake in ap-southeast-1:

- S3 bucket with a lifecycle rule that expires `tmp/` objects after 7 days
- Glue Data Catalog database
- Athena workgroup with a 1 GB per-query scan limit

## Usage

    terraform init
    terraform plan
    terraform apply
    terraform destroy

Set `bucket_name` to a globally unique S3 bucket name.

## Notes

- State is local and not committed. For a team, use a remote backend such as S3 with locking.
- Resources in this setup cost nothing when empty.
