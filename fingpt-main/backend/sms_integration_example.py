# Example SMS Integration Options
# Choose one of these services for production:

# 1. TWILIO INTEGRATION
"""
pip install twilio

from twilio.rest import Client

def send_sms_twilio(phone_number: str, otp: str) -> bool:
    account_sid = 'your_account_sid'
    auth_token = 'your_auth_token'
    client = Client(account_sid, auth_token)
    
    try:
        message = client.messages.create(
            body=f'Your FinGPT OTP is: {otp}. Valid for 5 minutes.',
            from_='+1234567890',  # Your Twilio number
            to=f'+91{phone_number}'
        )
        return True
    except Exception as e:
        print(f"Twilio error: {e}")
        return False
"""

# 2. AWS SNS INTEGRATION
"""
pip install boto3

import boto3

def send_sms_aws(phone_number: str, otp: str) -> bool:
    sns = boto3.client('sns', region_name='us-east-1')
    
    try:
        response = sns.publish(
            PhoneNumber=f'+91{phone_number}',
            Message=f'Your FinGPT OTP is: {otp}. Valid for 5 minutes.'
        )
        return True
    except Exception as e:
        print(f"AWS SNS error: {e}")
        return False
"""

# 3. FAST2SMS (Indian SMS Service)
"""
pip install requests

import requests

def send_sms_fast2sms(phone_number: str, otp: str) -> bool:
    url = "https://www.fast2sms.com/dev/bulkV2"
    
    payload = {
        'authorization': 'YOUR_API_KEY',
        'variables_values': otp,
        'route': 'otp',
        'numbers': phone_number,
    }
    
    try:
        response = requests.post(url, data=payload)
        return response.status_code == 200
    except Exception as e:
        print(f"Fast2SMS error: {e}")
        return False
"""

# 4. MSG91 (Indian SMS Service)
"""
pip install requests

import requests

def send_sms_msg91(phone_number: str, otp: str) -> bool:
    url = f"https://api.msg91.com/api/v5/otp?otp={otp}&mobile=91{phone_number}"
    
    headers = {
        'authkey': 'YOUR_AUTH_KEY',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(url, headers=headers)
        return response.status_code == 200
    except Exception as e:
        print(f"MSG91 error: {e}")
        return False
"""