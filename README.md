# 🚀 OpsPulse

OpsPulse is an always-on AI-powered DevOps assistant built using Amazon Bedrock, AWS Lambda, Amazon EventBridge, and Amazon S3.

It automatically generates a daily DevOps morning briefing and stores the generated report in Amazon S3 without requiring any manual intervention.

---

## 📌 Features

- 🤖 AI-generated DevOps morning briefing using Amazon Bedrock (Nova Lite)
- ⏰ Automatic execution using Amazon EventBridge Scheduler
- ⚡ Serverless architecture with AWS Lambda
- ☁️ Automatically stores generated reports in Amazon S3
- 📊 CloudWatch logging for monitoring and troubleshooting
- 🔒 IAM roles for secure service permissions

---

## 🏗️ Architecture

```
Amazon EventBridge (Daily Schedule)
                │
                ▼
        AWS Lambda (OpsPulse)
                │
                ▼
   Amazon Bedrock (Nova Lite)
                │
                ▼
     Amazon S3 (Daily Briefings)
```

---

## 🛠️ AWS Services Used

- Amazon Bedrock (Nova Lite)
- AWS Lambda
- Amazon EventBridge Scheduler
- Amazon S3
- Amazon CloudWatch
- AWS Identity and Access Management (IAM)

---

## 🚀 How It Works

1. Amazon EventBridge triggers the Lambda function every day.
2. Lambda sends a prompt to Amazon Bedrock (Nova Lite).
3. Bedrock generates a DevOps morning briefing containing:
   - AWS Tip of the Day
   - Kubernetes Tip
   - Terraform Tip
   - DevOps Interview Question
   - Motivational Quote
4. Lambda stores the generated briefing as a timestamped text file in Amazon S3.
5. CloudWatch logs capture each execution for monitoring.

---

## 📂 Project Structure

```
OpsPulse/
│
├── lambda_function.py
├── requirements.txt
├── README.md
├── architecture.png
└── screenshots/
```

---

## 📸 Screenshots

- Amazon Bedrock (Nova Lite)
- AWS Lambda Function
- Lambda Test Execution
- Amazon EventBridge Schedule
- Amazon CloudWatch Logs
- Amazon S3 Bucket
- Generated AI Briefing

---

## 💡 Future Enhancements

- Email notifications using Amazon SES
- Slack or Microsoft Teams integration
- GitHub activity summaries
- Personalized learning recommendations
- Amazon DynamoDB for historical briefing storage

---

## 👨‍💻 Author

**Ashwin Venkatesan**

Built as part of the **AWS Community Builders Weekend Agent Challenge**.