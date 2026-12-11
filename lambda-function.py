import json
from datetime import datetime, timezone

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    task_title = params.get("task", "Deploy Full-Stack Serverless App on AWS")
    environment = params.get("env", "Production (ap-south-1)")

    payload = {
        "status": "HEALTHY",
        "project": "Serverless Cloud Operations & Task Portal",
        "intern": "Sujal Pandey (CDS/INT/2026/26110569)",
        "task_submitted": task_title,
        "environment": environment,
        "services_active": [
            "Amazon S3 (Static Frontend Hosting)",
            "Amazon API Gateway (HTTP API)",
            "AWS Lambda (Python 3.12 Compute)",
            "AWS IAM & CloudWatch (Security & Logging)"
        ],
        "verified_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(payload)
    }
