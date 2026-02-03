# prueba_relay_p25.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import dotenv_values

config = dotenv_values(".env")

msg = MIMEMultipart()
msg['From'] = config.get("FROM_ADDRESS")
msg['To'] = 'venancio.morales@huayicompressor.es'
msg['Subject'] = 'Prueba Relay Puerto 25'
msg.attach(MIMEText('Prueba sin autenticación', 'plain', 'utf-8'))

try:
    server = smtplib.SMTP(config.get("SMTP_SERVER"), 25)  # Puerto 25, sin starttls
    server.sendmail(config.get("FROM_ADDRESS"), ['venancio.morales@huayicompressor.es'], msg.as_string())
    server.quit()
    print("✓ ¡ÉXITO! Relay en puerto 25 funciona")
except Exception as e:
    print(f"✗ Error: {e}")