import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import sys
from io import StringIO
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime


# Load environment variables
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(env_path)

# Set UTF-8 encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


def send_email(subject, body, attachments=None, receiver=None):
    """
    Send email with attachments - CLEAN OUTPUT
    
    Args:
        subject (str): Email subject
        body (str): Email body text
        attachments (list): List of file paths to attach
        receiver (str): Override receiver email (optional)
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Get credentials from .env
    sender = os.getenv("EMAIL_SENDER", "tarantinohgum97@gmail.com")
    password = os.getenv("EMAIL_PASSWORD", "xiar oqui xkjz kgsb")
    
    # Use custom receiver or fallback to .env
    if receiver:
        receiver_email = receiver
    else:
        receiver_email = os.getenv("EMAIL_RECEIVER", "kokusiimacharity@gmail.com")
    
    # Create message
    msg = MIMEMultipart()
    msg['From'] = sender
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    # Attach files
    if attachments:
        for filepath in attachments:
            filepath = str(filepath)
            if os.path.exists(filepath):
                with open(filepath, "rb") as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename={os.path.basename(filepath)}'
                    )
                    msg.attach(part)
                    print(f"   📎 Attached: {os.path.basename(filepath)}")
            else:
                print(f"File not found: {filepath}")
    
    # Send - SUPPRESS RAW OUTPUT
    try:
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = StringIO()
        sys.stderr = StringIO()
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        server.quit()
        
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        
        print(f"   ✅ Email sent to: {receiver_email}")
        return True
        
    except Exception as e:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        print(f"Error: {e}")
        return False


def send_etl_report(summary, attachments=None, receiver=None):
    """
    Send ETL pipeline completion report
    
    Args:
        summary (dict): Summary statistics from ETL pipeline
        attachments (list): List of file paths to attach
        receiver (str): Email address to send to
    """
    
    subject = f"ETL Pipeline Report - {datetime.now().strftime('%Y-%m-%d')}"
    
    body = f"""
ETL PIPELINE COMPLETION REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📊 SUMMARY STATISTICS
{'=' * 40}
Total Orders:      {summary.get('Total Orders', 0):,}
Total Sales:       ${summary.get('Total Sales', 0):,.2f}
Total Profit:      ${summary.get('Total Profit', 0):,.2f}
Avg Profit Margin: {summary.get('Average Profit Margin', 0):.2f}%
Unique Categories: {summary.get('Unique Categories', 0)}
High Value Orders: {summary.get('High Value Orders', 0):,}
Loss Orders:       {summary.get('Loss Orders', 0):,}

ATTACHMENTS
{'=' * 40}
- sales_data_clean.csv (processed data)
- summary_report.txt (full report)

Pipeline completed successfully.
Dashboard available in Power BI.

---
This is an automated report from your ETL Pipeline.
"""
    
    return send_email(subject, body, attachments, receiver)


# ====== TEST RUN ======
if __name__ == "__main__":
    # Test email with sample summary
    test_summary = {
        "Total Orders": 5000,
        "Total Sales": 1234567.89,
        "Total Profit": 123456.78,
        "Average Profit Margin": 10.0,
        "Unique Categories": 3,
        "High Value Orders": 1250,
        "Loss Orders": 500
    }
    
    test_attachments = [
        "data/output/sales_data_clean.csv",
        "data/output/summary_report.txt"
    ]
    
    print("Testing email sender...")
    send_etl_report(test_summary, test_attachments)