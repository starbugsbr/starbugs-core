import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet

load_dotenv()

# Puxamos a chave uma única vez na inicialização do módulo (Eficiência de Memória)
_raw_key = os.getenv("STARBUGS_SECRET_KEY")

if not _raw_key:
    raise RuntimeError("❌ FALHA CRÍTICA: Variável STARBUGS_SECRET_KEY ausente no .env!")

# Instanciamos o motor de criptografia como um Singleton
cipher_suite = Fernet(_raw_key.encode())

def encrypt_data(data: str) -> str:
    return cipher_suite.encrypt(data.encode()).decode()

def decrypt_data(encrypted_data: str) -> str:
    return cipher_suite.decrypt(encrypted_data.encode()).decode()