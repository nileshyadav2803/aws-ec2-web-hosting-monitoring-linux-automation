# Automation scripts

- `health_checks.sh`: reports uptime/load, memory, root disk usage, Docker container status, and local HTTP response. During the project it was scheduled every five minutes with Cron and appended to a local log file on EC2. It is report-only; it does not alert or remediate.
- `aws_status.py`: manually queries EC2 instance details and CloudWatch metric alarm states in `ap-southeast-2` using Boto3. It was not scheduled by Cron.

The original EC2 resources and instance IAM role have been decommissioned. To run the Python script in a new environment, install Boto3 and configure AWS credentials/permissions securely. Do not hard-code keys.
