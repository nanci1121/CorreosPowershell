# prueba_envio.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import dotenv_values

config = dotenv_values(".env")

msg = MIMEMultipart()
msg['From'] = config.get("FROM_ADDRESS")
msg['To'] = "inetum@cc.local"  # Prueba contigo mismo
msg['Subject'] = 'Prueba SMTP desde inetum@cc.local'
msg.attach(MIMEText('Este es un correo de prueba', 'plain', 'utf-8'))

try:
    server = smtplib.SMTP(config.get("SMTP_SERVER"), int(config.get("SMTP_PORT")))
    server.starttls()
    server.login(config.get("LOGIN_USER"), config.get("SMTP_PASSWORD"))
    server.sendmail(config.get("FROM_ADDRESS"), ["inetum@cc.local"], msg.as_string())
    server.quit()
    print("✓ ¡ÉXITO! Correo enviado correctamente desde 10.192.92.10")
except Exception as e:
    print(f"✗ Error: {e}")