import json
import boto3
from botocore.exceptions import ClientError

def lambda_handler(event, context):
    print("Lambda function started")  # Debug log
    print(f"Received event: {event}")  # Log the entire event
    
    try:
        # Parse the incoming JSON from API Gateway
        body = json.loads(event['body'])
        name = body['name']
        email = body['email']
        message = body['message']
        print(f"Parsed body: name={name}, email={email}, message={message}")  # Debug log
        
        # Set up SES client
        ses = boto3.client('ses')
        
        # Email details
        sender = 'yourverifiedsender@example.com'  # Replace with your verified SES sender email
        recipient = 'yourrecipient@example.com'    # Replace with verified recipient email
        subject = f'New Contact Form Submission from {name}'
        body_text = f'Name: {name}\nEmail: {email}\nMessage: {message}'
        
        print(f"Sending email from {sender} to {recipient}")  # Debug log
        # Send email via SES
        response = ses.send_email(
            Destination={'ToAddresses': [recipient]},
            Message={
                'Body': {'Text': {'Charset': 'UTF-8', 'Data': body_text}},
                'Subject': {'Charset': 'UTF-8', 'Data': subject}
            },
            Source=sender
        )
        print(f"SES response: {response}")  # Debug log
        return {
            'statusCode': 200,
            'body': json.dumps('Email sent successfully!')
        }
    except ClientError as e:
        print(f"SES error: {e.response['Error']['Message']}")  # Debug log
        return {
            'statusCode': 500,
            'body': json.dumps('Error sending email.')
        }
    except Exception as e:
        print(f"General error: {str(e)}")  # Debug log
        return {
            'statusCode': 500,
            'body': json.dumps(f'Error: {str(e)}')
        }