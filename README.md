# Contact Form App (AWS Serverless)

## 📌 About
This is a simple web application that allows users to submit a contact form, which is then emailed using AWS services. It uses S3 for hosting, API Gateway, Lambda, and SES (Simple Email Service).

## 🛠 Tech Stack
- HTML/CSS (Frontend)
- AWS S3 (Static website hosting)
- AWS API Gateway (API endpoint)
- AWS Lambda (Backend processing in Python)
- AWS SES (Email sending)

## 📂 Project Setup

### 1️⃣ Prerequisites
- AWS account
- AWS CLI installed & configured
- Verified email in SES

### 2️⃣ Steps to Deploy
1. Create and configure an S3 bucket for static website hosting.
    -Go to the AWS Console → S3 → Create bucket.
    -Name it (e.g., `contact-form-bucket`).
    -Enable **Static website hosting** in the bucket properties.
    -Update bucket policy for public access
    -Upload your `index.html`

2. Create an IAM role for lambda to be able to access SES: "AmazonSESFullAccess" (for sending emails) and "AWSLambdaBasicExecutionRole" (for logs).

3. Create a Lambda function with Python script.
    -Go to AWS Lambda → Create function → Author from scratch.
    -Runtime: **Python 3.9** (or newer).
    -Click on **Change default execution role** and choose **use an existing role** and add the previously      created IAM role.
    -Add your `lambda_function.py` code and deploy.

4. Add environment variables in code:
    -`SENDER_EMAIL` = Your verified SES email (From address)
    -`RECIPIENT_EMAIL` = Where to send form messages
    -`SES_REGION` = e.g., `us-east-1`
    -`CORS_ORIGIN` = Your S3 site URL (or `*` for testing)

5. Create an API Gateway REST API and integrate it with the Lambda.
    -Go to API Gateway → Create API → REST API.
    -Create a new resource `/contact`.
    -Create a `POST` method and link it to your Lambda.
    -Enable CORS in API Gateway for your S3 domain.
    -Deploy the API to a stage and note the Invoke URL.

6. Update the HTML form action to point to the API endpoint. In your `index.html`, update the `<form action="...">` to your API endpoint URL using CLI or update locally and re-upload.

9. Test the form by sending a message.
    -Open your S3 website URL in a browser.
    -Fill out the form and submit.
    -Check your recipient email for the message.
