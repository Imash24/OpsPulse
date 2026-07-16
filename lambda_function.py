import json
import boto3
from datetime import datetime

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
s3 = boto3.client("s3")

BUCKET_NAME = "opspulse-briefings-ashwin"

def lambda_handler(event, context):

    prompt = """
You are OpsPulse, an AI DevOps assistant.

Generate today's morning briefing.

Include:
- AWS Tip of the Day
- Kubernetes Tip
- Terraform Tip
- One DevOps Interview Question
- One Motivational Quote

Keep it concise and practical.
"""

    response = bedrock.invoke_model(
        modelId="amazon.nova-lite-v1:0",
        body=json.dumps({
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        })
    )

    body = json.loads(response["body"].read())

    briefing = json.dumps(body, indent=2)

    filename = datetime.utcnow().strftime("%Y-%m-%d-%H-%M") + ".txt"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=filename,
        Body=briefing,
        ContentType="text/plain"
    )

    print("Morning briefing saved to S3:", filename)

    return {
        "statusCode": 200,
        "body": "Saved to S3 successfully!"
    }