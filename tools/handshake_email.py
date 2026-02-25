import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def test_email_connection():
    print("Testing Email SMTP connection...")
    
    sender = os.getenv("EMAIL_SENDER")
    password = os.getenv("EMAIL_PASSWORD")
    recipient = os.getenv("EMAIL_RECIPIENT")
    
    if not all([sender, password, recipient]):
        print("❌ Error: Missing EMAIL credentials in .env")
        return False
        
    try:
        # Determine SMTP server based on sender email
        # Defaulting to Gmail for this test
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        
        if "@yahoo" in sender:
            smtp_server = "smtp.mail.yahoo.com"
        elif "@outlook" in sender or "@hotmail" in sender:
            smtp_server = "smtp-mail.outlook.com"
            
        print(f"Connecting to {smtp_server}:{smtp_port}...")
        
        # Setup SMTP session
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        
        # Login
        server.login(sender, password)
        print("✅ Login successful!")
        
        # Create a test email
        msg = MIMEMultipart()
        msg['From'] = sender
        msg['To'] = recipient
        msg['Subject'] = "Protocol B.L.A.S.T. - SMTP Handshake Test"
        
        body = "If you are reading this, the Layer 2 -> Layer 3 email handshake was successful."
        msg.attach(MIMEText(body, 'plain'))
        
        # Send
        print(f"Sending test email to {recipient}...")
        server.send_message(msg)
        print("✅ Test email sent successfully!")
        
        server.quit()
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {str(e)}")
        return False

if __name__ == "__main__":
    test_email_connection()
