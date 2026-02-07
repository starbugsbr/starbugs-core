import os
from dotenv import load_dotenv

# Localiza o .env na raiz
load_dotenv()

def realizar_handshake():
    api_key = os.getenv("MOLTBOOK_APP_KEY")
    print("\n" + "="*40)
    print("🛰️  [SISTEMA CORE]: ENVIANDO HANDSHAKE")
    print("="*40)
    
    if api_key:
        print(f"✅ SUCESSO: Chave detectada! Final: (...{api_key[-4:]})")
        return True
    else:
        print("❌ ERRO: O .env está na raiz, mas a chave está vazia!")
        return False