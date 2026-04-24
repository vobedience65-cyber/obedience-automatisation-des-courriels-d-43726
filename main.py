import smtplib, time, random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_prospect_emails(leads, config):
    server = smtplib.SMTP(config['smtp_server'], config['port'])
    server.starttls()
    server.login(config['email'], config['password'])

    for lead in leads:
        msg = MIMEMultipart()
        msg['From'] = config['email']
        msg['To'] = lead['email']
        msg['Subject'] = f"Quick question for {lead['name']}"
        
        body = f"Hi {lead['name']}, I noticed your work at {lead['company']}..."
        msg.attach(MIMEText(body, 'plain'))
        
        try:
            server.send_message(msg)
            print(f"Sent to {lead['email']}")
        except Exception as e:
            print(f"Failed {lead['email']}: {e}")
        
        time.sleep(random.uniform(30, 120)) # Anti-spam delay
    
    server.quit()

# Usage
leads_data = [{'name': 'Alice', 'email': 'alice@example.com', 'company': 'TechCorp'}]
config_data = {'smtp_server': 'smtp.gmail.com', 'port': 587, 'email': 'me@gmail.com', 'password': 'app-password'}
send_prospect_emails(leads_data, config_data)