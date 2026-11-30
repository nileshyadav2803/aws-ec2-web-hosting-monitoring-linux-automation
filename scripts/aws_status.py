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
