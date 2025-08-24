from ftplib import FTP, error_perm, all_errors
import os

# --- Configuración FTP ---
FTP_HOST = "127.0.0.1"       # o la IP de tu servidor FTP
FTP_USER = "testuser"
FTP_PASS = "12345"
archivo_local = "prueba.txt"
archivo_remoto = "prueba.txt"

# Verifica que el archivo existe localmente
if not os.path.isfile(archivo_local):
    print(f"❌ El archivo local '{archivo_local}' no existe.")
    exit(1)

ftp = None

try:
    print("🔄 Conectando al servidor FTP...")
    ftp = FTP(FTP_HOST, timeout=10)  # timeout para evitar colgarse
    print("✅ Conexión establecida.")

    print("🔑 Intentando login...")
    ftp.login(FTP_USER, FTP_PASS)
    print("✅ Login correcto.")

    print(f"📤 Subiendo '{archivo_local}' como '{archivo_remoto}'...")
    with open(archivo_local, "rb") as f:
        ftp.storbinary(f"STOR {archivo_remoto}", f)
    print("✅ Archivo subido correctamente.")

except error_perm as e:
    print(f"❌ Error de permisos o login: {e}")
except all_errors as e:
    print(f"❌ Error FTP: {e}")
except Exception as e:
    print(f"❌ Error inesperado: {e}")
finally:
    if ftp:
        try:
            ftp.quit()
            print("✅ Desconectado del FTP correctamente.")
        except Exception:
            print("⚠️ No se pudo cerrar la conexión FTP.")
