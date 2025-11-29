from twilio.rest import Client

# Twilio credentials (replace with your real values)
account_sid = "sid"
auth_token = "TOKEN"

client = Client(account_sid, auth_token)

# Sender & Receiver numbers
twilio_number = "+1234567890"   
receiver_number = "+910789654123"   

# Message you want to send
message_text = "Hello! This is an automated SMS sent using Python & Twilio."

try:
    message = client.messages.create(
        body=message_text,
        from_=twilio_number,
        to=receiver_number
    )
    print("Message Sent Successfully! SID:", message.sid)

except Exception as e:
    print("Error:", e)
