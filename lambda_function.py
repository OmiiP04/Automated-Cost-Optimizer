import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    instance_id = "INSTANCE_ID"

    ec2.stop_instances(
        InstanceIds=[instance_id]
    )

    return {
        "statusCode": 200,
        "body": f"Stopped {instance_id}"
    }