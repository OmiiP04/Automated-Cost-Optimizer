# Automated Cost Optimizer using AWS Lambda & EventBridge

## Overview

This project automatically stops idle Amazon EC2 instances using AWS Lambda and EventBridge schedules, helping reduce unnecessary AWS costs.

## AWS Services Used

* AWS Lambda
* Amazon EC2
* Amazon EventBridge
* Amazon CloudWatch
* IAM

## Architecture

EventBridge Schedule → Lambda Function → EC2 Instance

## Workflow

1. EventBridge triggers Lambda every 5 minutes.
2. Lambda checks the configured EC2 instance.
3. If the instance is running, Lambda stops it.
4. CloudWatch logs record execution details.

## Project Benefits

* Reduces cloud infrastructure costs
* Demonstrates AWS automation
* Uses serverless architecture
* Requires no dedicated monitoring server

## Future Improvements

* Stop instances only when CPU utilization is below a threshold.
* Send SNS notifications before stopping instances.
* Manage multiple EC2 instances using tags.
* Generate cost-saving reports.

## Author

Om Patil
