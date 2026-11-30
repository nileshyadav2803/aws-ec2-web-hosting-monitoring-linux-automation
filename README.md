# AWS EC2 Web Hosting, Docker Deployment, Monitoring & Linux Automation
live link -https://nileshyadav2803.github.io/aws-ec2-web-hosting-monitoring-linux-automation/

A hands-on AWS and Linux operations project by **Nilesh Indradev Yadav**. The project covers building a static website, packaging it with Docker and Nginx, publishing the container image to Docker Hub, deploying it on Amazon EC2, configuring CloudWatch monitoring and SNS email notifications, automating server checks, and investigating container downtime.

> **Project status:** The EC2 deployment, monitoring exercises, notification test, automation and troubleshooting activities were completed and documented. The AWS project infrastructure was subsequently decommissioned. The original EC2 website endpoint is therefore **not currently live**. The source files, Docker Hub image and implementation screenshots were retained. This repository contains the project showcase website and its evidence; publishing it with GitHub Pages is a separate static-hosting step.

---

## Project at a glance

| Area | What was implemented |
|---|---|
| Cloud platform | Amazon Web Services (AWS), Sydney Region (`ap-southeast-2`) |
| Compute | Amazon EC2, `t3.micro`, Amazon Linux 2023 |
| Remote administration | MobaXterm over SSH (`ec2-user`) |
| Containerization | Docker and Docker Hub |
| Web server | Nginx using the `nginx:alpine` image |
| Monitoring | Amazon CloudWatch and CloudWatch Agent |
| Notifications | CloudWatch alarms, Amazon SNS and email |
| Linux operations | Bash, `cron` / `crond`, local log files |
| AWS automation | Python and Boto3 read-only API queries |
| Troubleshooting | Container-state checks, Nginx logs and manual recovery |
| Evidence | 35 numbered implementation screenshots plus 2 supporting screenshots |

## Objectives

- Build and test a static website locally.
- Package the website into a Docker image using Nginx.
- Publish and verify the image in Docker Hub.
- Launch and administer an Amazon Linux 2023 EC2 instance.
- Connect to the server securely through MobaXterm and SSH.
- Deploy the container and verify HTTP access to the website.
- Collect CPU, memory and disk metrics and configure CloudWatch alarms.
- Verify the CloudWatch-to-SNS-to-email notification path.
- Automate recurring Linux health checks with Bash and Cron.
- Query EC2 and CloudWatch alarm information using Python and Boto3.
- Practice container recovery after an EC2 restart and during deliberate container downtime.
- Decommission project resources after testing and preserve the project evidence.

## Architecture

The following diagram represents the **historical project deployment and operations flow**. It does not represent currently running AWS infrastructure.

```mermaid
flowchart LR
    A[Windows 11<br/>VS Code / HTML / CSS] --> B[Docker Desktop<br/>Build and test]
    B --> C[Docker Hub<br/>Image registry]
    C --> D[Amazon EC2<br/>Amazon Linux 2023]
    E[MobaXterm<br/>SSH administration] --> D
    D --> F[Nginx container<br/>HTTP on port 80]
    F --> G[Browser]

    D --> H[EC2 CPU metric]
    D --> I[CloudWatch Agent<br/>Memory and disk]
    H --> J[CloudWatch alarms]
    I --> J
    J --> K[Amazon SNS]
    K --> L[Email notification]

    D --> M[Bash health-check script]
    N[Cron / crond<br/>Every 5 minutes] --> M
    M --> O[Local health_check.log]
    P[Python / Boto3] --> Q[EC2 and CloudWatch APIs]
```

### Deployment path

1. The website was created and tested on Windows 11.
2. Docker packaged the static site with Nginx.
3. The image was pushed to Docker Hub.
4. An Amazon Linux 2023 EC2 instance was launched in `ap-southeast-2`.
5. The server was accessed using MobaXterm over SSH.
6. Docker was installed and the published image was pulled and run on EC2.
7. The website was tested through the EC2 public address over HTTP port 80.

### Monitoring and notification path

- **CPU:** collected as a standard EC2 CloudWatch metric.
- **Memory and disk:** collected from the guest operating system by the CloudWatch Agent.
- **Alarms:** three project alarms were configured for CPU, memory and disk.
- **Notifications:** alarm actions were connected to an SNS email subscription, which was confirmed.

### Linux automation path

Cron was configured to run the Bash health-check script every five minutes and append its output and errors to a local log file on the EC2 instance. The Python/Boto3 script was executed manually; it was **not** scheduled by Cron.

---

## Technology stack

| Technology | Role in the project |
|---|---|
| AWS EC2 | Hosted the Linux server and Docker container |
| Amazon Linux 2023 | EC2 operating system |
| MobaXterm | SSH terminal used from Windows to administer EC2 |
| Docker | Built and ran the Nginx website container |
| Docker Hub | Stored and distributed the container image |
| Nginx | Served the static website from the container |
| IAM | Supplied an instance role for AWS service access |
| Amazon CloudWatch | Stored and evaluated monitoring metrics and alarms |
| CloudWatch Agent | Collected guest OS memory and disk metrics |
| Amazon SNS | Delivered alarm state-change notifications by email |
| Bash | Reported server, memory, disk, Docker and HTTP status |
| Cron / crond | Scheduled the Bash health check every five minutes |
| Python | Queried AWS resource and alarm information |
| Boto3 | Python SDK used to call EC2 and CloudWatch APIs |
| HTML / CSS | Website presentation and layout |

---

## Container image and Docker workflow

The project used the official lightweight Nginx Alpine image. The Dockerfile in this project showcase package is:

```dockerfile
FROM nginx:alpine

COPY index.html style.css /usr/share/nginx/html/
COPY screenshots/ /usr/share/nginx/html/screenshots/

EXPOSE 80
```

The website files are copied into Nginx's default web root, and the container listens on port 80.

### Build and run locally

Run these commands from the directory containing the Dockerfile, `index.html`, `style.css` and `screenshots/`:

```bash
docker build -t aws-ec2-web-host:v1 .
docker run -d --name aws-ec2-web-host -p 8080:80 aws-ec2-web-host:v1
```

Open `http://localhost:8080` in a browser to test the container. To inspect or stop it:

```bash
docker ps -a
docker logs aws-ec2-web-host
docker stop aws-ec2-web-host
```

To remove the local test container before creating another one:

```bash
docker rm aws-ec2-web-host
```

### Docker Hub image

The project image was published under:

- **Repository:** [`nileshyadavny/aws-ec2-web-host`](https://hub.docker.com/r/nileshyadavny/aws-ec2-web-host)
- **Recorded tag:** `v1`
- **Recorded digest:** `sha256:3dcb355280dd2ce30f802c2737988dd8b1ae9f2eb641dc4cc9bd35919cf48106`

The image digest identifies the image that was recorded during the project. The Docker Hub repository is retained for reference; this README does not claim that the currently packaged showcase website was rebuilt and pushed under the same tag after the later website update.

Typical image publication commands (authenticate interactively; do not put a password or token in shell history):

```bash
docker tag aws-ec2-web-host:v1 nileshyadavny/aws-ec2-web-host:v1
docker login
docker push nileshyadavny/aws-ec2-web-host:v1
```

### Historical EC2 deployment

During the project, the Docker image was pulled and run on the EC2 instance with the website exposed on HTTP port 80. The instance used Amazon Linux 2023, instance type `t3.micro`, and the Sydney region (`ap-southeast-2`). MobaXterm was used to connect over SSH as `ec2-user`.

For a fresh reproduction, create a new EC2 instance, configure a suitable IAM role, install Docker, pull the desired image, and run it. Restrict SSH (TCP 22) to your own trusted IP address; expose HTTP (TCP 80) only as broadly as the website's intended audience requires. The original project instance has been terminated, so the old public IP and endpoint should not be expected to work.

Example container command on a newly prepared host:

```bash
docker pull nileshyadavny/aws-ec2-web-host:v1
docker run -d --name aws-ec2-web-host -p 80:80 nileshyadavny/aws-ec2-web-host:v1
docker ps
curl -I http://localhost
```

---

## CloudWatch monitoring and alarm configuration

The project monitored three server signals:

| Signal | Metric | Source | Purpose |
|---|---|---|---|
| CPU | `CPUUtilization` | Standard EC2 metric | Observe EC2 processor utilization |
| Memory | `mem_used_percent` | CloudWatch Agent | Observe guest OS memory utilization |
| Disk | `disk_used_percent` | CloudWatch Agent | Observe filesystem utilization; root path `/`, filesystem `xfs` |

### Alarm evaluation settings

All three project alarms used the following recorded configuration:

| Setting | Configuration |
|---|---|
| Threshold | Greater than 80% (`> 80%`) |
| Statistic | Average |
| Period | 5 minutes |
| Evaluation window | 10 minutes |
| Datapoints to alarm | 2 out of 2 |
| Missing data treatment | Treat missing data as missing |
| Alarm actions | Enabled |

With a five-minute period and two out of two datapoints, both datapoints in the two-period evaluation window must breach the threshold for the alarm to enter `ALARM`. The three alarm states are:

- **OK:** the latest evaluated data does not meet the alarm condition.
- **ALARM:** the configured evaluation condition has been met.
- **INSUFFICIENT_DATA:** there is not enough data to determine the state.

The alarms sent notifications; they did **not** restart the Docker container or automatically remediate the EC2 host.

### SNS email notification test (S34–S35)

The SNS email subscription was confirmed. The notification path was then tested manually from AWS CloudShell by setting the memory alarm state to `ALARM`:

```bash
aws cloudwatch set-alarm-state \
  --alarm-name "AWS-Project-High-Memory-Alarm" \
  --state-value ALARM \
  --state-reason "Testing CloudWatch alarm notification"
```

**Observed result:** the CloudWatch memory alarm visibly changed to `In alarm`, an AWS state-change email was received, and the alarm subsequently returned to `OK` after CloudWatch reevaluated the metric. The captured evidence is `S34-triggerd-alarm-testing.png` and `S35-Cloudwatch-SNS-Email-Verified.png`.

**What this test proves:** the manually triggered alarm state-change notification action successfully passed through the configured alarm action and SNS email delivery path.

**What this test does not prove:** it was not a real memory threshold breach, it did not create RAM pressure, and it did not verify that actual memory usage exceeded 80%. No RAM stress test was performed.

#### Safety notes for repeating the test

1. Confirm the AWS account, region (`ap-southeast-2`) and exact alarm name before running the command.
2. Confirm the intended alarm has the correct SNS action and a confirmed email subscription.
3. Understand that setting the alarm state manually can send a real email to every subscribed endpoint.
4. Use a clearly labelled test reason and notify anyone sharing the notification destination.
5. The caller needs permission to set the alarm state (for example, `cloudwatch:SetAlarmState`).
6. Check the alarm history and state after the test. CloudWatch can reevaluate the underlying metric and move the alarm back to its metric-driven state.
7. Do not describe this operation as a real metric breach or a memory-load test.

---

## Linux and Python automation

### 1. Bash server health check

The Bash script reported the server's uptime/load, memory, root filesystem usage, Docker container state and local HTTP response:

```bash
#!/bin/bash

echo "===== EC2 SERVER HEALTH CHECK ====="

echo ""
echo "--- Server Uptime & Load ---"
uptime

echo ""
echo "--- Memory Usage ---"
free -h

echo ""
echo "--- Disk Usage ---"
df -h /

echo ""
echo "--- Docker Container Status ---"
docker ps -a

echo ""
echo "--- Website HTTP Status ---"
curl -I http://localhost
```

The script was saved on EC2 as `/home/ec2-user/scripts/health_checks.sh` and made executable. It was run manually for verification.

### 2. Cron schedule

On Amazon Linux 2023, the `cronie` package was installed and the `crond` service was started and enabled. The current user's crontab contained:

```cron
*/5 * * * * /home/ec2-user/scripts/health_checks.sh >> /home/ec2-user/scripts/health_check.log 2>&1
```

Explanation:

- `*/5 * * * *` runs the command every five minutes.
- `>>` appends standard output to the log file instead of overwriting it.
- `2>&1` sends standard error to the same log file.
- The log file was checked and contained actual health-check output, including a running container and an HTTP `200 OK` response during verification.

**Scope:** the script is a report-only health check. It has no threshold evaluation, email alerting or automatic remediation. Its output was written to a local EC2 log file and was not forwarded to CloudWatch Logs.

### 3. Python and Boto3 AWS status query

A Python virtual environment was created and Boto3 installed. The following script queried EC2 instance details and CloudWatch metric alarm states in `ap-southeast-2`:

```python
import boto3

region = "ap-southeast-2"

ec2 = boto3.client("ec2", region_name=region)
cloudwatch = boto3.client("cloudwatch", region_name=region)

print("===== EC2 INSTANCE INFORMATION =====")

response = ec2.describe_instances()

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print("Instance ID:", instance["InstanceId"])
        print("State:", instance["State"]["Name"])
        print("Instance Type:", instance["InstanceType"])
        print("")

print("===== CLOUDWATCH ALARM STATUS =====")

alarms = cloudwatch.describe_alarms()

for alarm in alarms["MetricAlarms"]:
    print("Alarm:", alarm["AlarmName"])
    print("Status:", alarm["StateValue"])
    print("")
```

The script was executed manually. It initially returned `UnauthorizedOperation` because the EC2 role lacked the required EC2 describe permission. The project role was updated with `AmazonEC2ReadOnlyAccess`, after which the query completed and returned instance and alarm information.

**Credential and permission notes:** the script contains no hard-coded AWS access keys. It relied on the AWS credential provider available on the EC2 host. For a new implementation, prefer an instance profile and grant only the API actions needed (including `ec2:DescribeInstances` and `cloudwatch:DescribeAlarms`) rather than embedding credentials in source code. The original project IAM role has since been deleted during cleanup.

**Limitations:** this script was a manual read-only status query. It was not scheduled by Cron. It does not implement API pagination or custom exception handling.

---

## Troubleshooting exercises

### Case 1 — Container recovery after EC2 stop/start

**Observation:** after the EC2 instance was stopped and started, the existing container was still present but showed an `Exited` state. The public IPv4 address had changed.

**Recovery:**

```bash
docker ps -a
docker start aws-ec2-web-host
docker ps
```

The website was then checked using the instance's new public IP address.

**Learning:** an EC2 stop/start can change an automatically assigned public IPv4 address. In this exercise the container was restarted manually. Automatic container restart was not configured or verified.

### Case 2 — Deliberate container downtime and recovery

**Simulation:** the container was intentionally stopped to create a controlled service interruption.

```bash
docker stop aws-ec2-web-host
docker ps -a
docker logs --tail 20 aws-ec2-web-host
```

The browser confirmed that the website was unavailable while the container was stopped. The container was then started again:

```bash
docker start aws-ec2-web-host
docker ps
curl -I http://localhost
```

The website responded again after recovery.

**Learning:** inspect the container state and application logs before taking recovery action, then verify both container status and the HTTP response. This was a deliberate simulation, not an unexpected production incident.

---

## AWS resource cleanup

After implementation and evidence capture, the project infrastructure was decommissioned to reduce the risk of unnecessary ongoing AWS usage.

| Resource | Final observed action / state |
|---|---|
| EC2 instance `AWS-Project-Web-Server` | Termination initiated; console showed `Terminated` |
| EBS volumes | No volumes listed in the Sydney region |
| EBS snapshots | None listed in the reviewed snapshot summary |
| Elastic IPs | None found |
| CloudWatch alarms | Three project alarms deleted (CPU, memory and disk) |
| SNS topic `AWS-Project-Memory-Alarm` | Deleted after alarm cleanup |
| IAM role `EC2-CloudWatch-Role` | Deleted |
| Security Group `AWS-Web-Server-SG` | Deleted |
| VPC | One VPC retained; it was not deleted |

The default Security Group was not deleted. The remaining VPC was retained rather than removing shared or default networking without a need to do so.

A budget alert is a notification mechanism, not a hard spending cap. Removing project resources helps prevent further usage from those resources, but it does not erase costs already accrued. The billing overview showed an amount due of `$0.00` and usage covered by account credits at the time of review; Cost Explorer showed approximately `$0.10` month-to-date usage for the account. These were account-level values, not a claim that every dollar belonged to this project. Billing data can update with a delay, so review the AWS Bills and Cost Explorer pages for the relevant billing period.

The local source files, Docker Hub image and screenshots were retained. The EC2 instance, IAM role, project alarms, SNS topic and project Security Group are no longer available for live testing without recreating resources.

---

## Repository contents

The uploaded final project archive contained this structure:

```text
AWS_EC2_Web_Host_Final/
├── .nojekyll
├── Dockerfile
├── index.html
├── style.css
└── screenshots/
    ├── S01 ... S35 implementation evidence
    ├── python-boto3-setup.png
    └── Troubleshoot-docker-container-recovery.png
```

The 35 numbered screenshots are grouped as follows:

| Range | Evidence group |
|---|---|
| S01–S08 | Local website build, Docker testing and Docker Hub |
| S09–S16 | AWS budget, EC2 launch, MobaXterm SSH, Docker deployment and IAM |
| S17–S25 | CloudWatch Agent, memory/disk metrics, alarms and SNS subscription |
| S26–S33 | Container incident/recovery, Bash health check and Cron log |
| S34–S35 | Manual alarm-state test and SNS email confirmation |

Two additional supporting screenshots document the Python/Boto3 setup and Docker recovery troubleshooting notes.

---

## Run the showcase website with Docker

The Dockerfile in this archive builds the current project showcase page (the HTML/CSS portfolio and its screenshot gallery) into an Nginx image. From the repository root:

```bash
docker build -t aws-ec2-project-showcase:latest .
docker run -d --name aws-ec2-project-showcase -p 8080:80 aws-ec2-project-showcase:latest
```

Then open `http://localhost:8080`.

To stop and remove the showcase container:

```bash
docker stop aws-ec2-project-showcase
docker rm aws-ec2-project-showcase
```

This is a local reproduction of the showcase website. It does not recreate the decommissioned AWS EC2 environment.

---

## GitHub Pages

This repository is structured as a static website and includes a `.nojekyll` file. It can be published using **GitHub Pages** after the repository is created and the Pages source is configured in GitHub repository settings. A public Pages URL is not claimed here because the repository has not yet been published/configured in the supplied project state.

Typical repository settings after pushing the files:

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Select **Deploy from a branch**.
4. Choose the `main` branch and `/ (root)` folder.
5. Save and wait for GitHub Pages to publish the static site.

---

## Security and publishing checklist

Before making this repository public:

- Review screenshots for personal email addresses, AWS account identifiers, public IP addresses or other information you do not want to publish; redact sensitive details in image copies before committing them.
- Never commit `.pem` private keys, AWS access keys, secret access keys, session tokens, passwords, Docker Hub tokens or `.env` files.
- Do not paste credentials into source code, README examples, screenshots or Git history.
- Keep SSH access restricted to a trusted source IP when recreating an EC2 instance.
- Review the public Docker Hub repository contents and ensure no secrets are included in the image layers.

---

## Key learning outcomes

- Built and tested an Nginx-based Docker image and published it to Docker Hub.
- Deployed a containerized website to Amazon Linux 2023 on EC2.
- Administered a remote Linux host using MobaXterm and SSH.
- Distinguished standard EC2 CPU monitoring from guest OS metrics collected by the CloudWatch Agent.
- Configured threshold alarms and verified the SNS email delivery path with a clearly labelled manual alarm-state test.
- Wrote a Bash health-check script and scheduled it with Cron, verifying the local output log.
- Used Boto3 to query EC2 and CloudWatch data and resolved an IAM permission error.
- Practiced evidence-based Docker troubleshooting and manual container recovery.
- Decommissioned project AWS resources after testing and retained local evidence.

---

## Connect

- **LinkedIn:** [Nilesh Indradev Yadav](https://www.linkedin.com/in/nilesh-yadav-922951349)
- **GitHub profile:** [nileshyadav2803](https://github.com/nileshyadav2803)
- **Docker Hub:** [nileshyadavny/aws-ec2-web-host](https://hub.docker.com/r/nileshyadavny/aws-ec2-web-host)

---

**Project:** AWS EC2 Web Hosting, Docker Deployment, Monitoring & Linux Automation  
**Author:** Nilesh Indradev Yadav  
**Focus:** AWS Cloud Operations · Docker · Linux Administration · Monitoring · Automation · Troubleshooting
