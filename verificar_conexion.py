import smtplib
import socket
from dotenv import dotenv_values

def verificar():
    config = dotenv_values(".env")
    server_ip = config.get("SMTP_SERVER")
    port = int(config.get("SMTP_PORT", 587))
    user = config.get("LOGIN_USER")
    password = config.get("SMTP_PASSWORD")

    print(f"--- Verificando conexión a {server_ip}:{port} ---")

    # 1. Probar conexión a nivel Socket
    print(f"1. Probando conexión socket a {server_ip}...")
    try:
        socket.create_connection((server_ip, port), timeout=5)
        print("   [OK] El servidor responde en el puerto.")
    except Exception as e:
        print(f"   [ERROR] No se pudo conectar al puerto: {e}")
        return

    # 2. Probar protocolo SMTP
    print(f"2. Iniciando sesión SMTP...")
    try:
        server = smtplib.SMTP(server_ip, port, timeout=10)
        print(f"   [OK] Saludo SMTP recibido: {server.ehlo()[0]}")
        
        # 3. Probar STARTTLS
        print(f"3. Probando STARTTLS...")
        try:
            server.starttls()
            print("   [OK] STARTTLS iniciado correctamente.")
        except Exception as e:
            print(f"   [ERROR] Falló STARTTLS: {e}")
            server.quit()
            return

        # 4. Probar Autenticación
        print(f"4. Probando autenticación para usuario {user}...")
        try:
            server.login(user, password)
            print("   [OK] Autenticación exitosa.")
        except Exception as e:
            print(f"   [ERROR] Falló la autenticación: {e}")
            server.quit()
            return

        server.quit()
        print("\n--- ¡Verificación completada con éxito! ---")
        print("El script 'enviarCorreo.py' debería funcionar correctamente.")

    except Exception as e:
        print(f"   [ERROR] Error durante la comunicación SMTP: {e}")

if __name__ == "__main__":
    verificar()
