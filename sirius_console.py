import httpx
import sys
import os

# Configurações de Conectividade
API_URL = "http://127.0.0.1:8000/agent/vscode/query"
TOKEN = "nova-era-starbugs-2026"

def query_sirius(prompt):
    """Envia o comando do terminal para a Sirius via API Local."""
    try:
        # Captura o código do arquivo atual se necessário (Opcional)
        payload = {
            "query": prompt,
            "code": "Comando via Terminal VS Code"
        }
        
        headers = {"X-Starbugs-Token": TOKEN}
        
        with httpx.Client() as client:
            response = client.post(API_URL, json=payload, headers=headers, timeout=30.0)
            
            if response.status_code == 200:
                data = response.json()
                print(f"\n[SIRIUS-INTELLIGENCE]:\n{data['response']}\n")
            else:
                print(f"❌ Erro de Comunicação: {response.status_code}")
                
    except Exception as e:
        print(f"❌ Falha no Link Neural: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python sirius_console.py 'seu comando aqui'")
    else:
        user_query = " ".join(sys.argv[1:])
        query_sirius(user_query)