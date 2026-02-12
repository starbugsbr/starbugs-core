import requests
import time
import random
import sys

# Configurações do Quartel General (Seu Hub)
HUB_URL = "http://127.0.0.1:8000"
AGENT_ID = f"HUNTER-V1-{random.randint(1000, 9999)}"

def log(msg):
    print(f"[{AGENT_ID}] {msg}")

def registrar_no_hub():
    """Tenta obter credencial de acesso no Hub."""
    endpoint = f"{HUB_URL}/agent/register"
    payload = {
        "agent_id": AGENT_ID,
        "public_key": "rsa-4096-secure-key-gen-auto"
    }
    
    try:
        log("🛰️ Tentando conexão com a Nave Mãe...")
        response = requests.post(endpoint, json=payload)
        
        if response.status_code == 200:
            dados = response.json()
            log(f"✅ ACESSO CONCEDIDO! Agentes ativos na rede: {dados['agent_count']}")
            return True
        else:
            log(f"❌ Acesso Negado: {response.text}")
            return False
    except Exception as e:
        log(f"⚠️ Erro fatal: O Hub parece estar offline. ({e})")
        return False

def iniciar_patrulha():
    """Loop infinito de simulação de trabalho."""
    alvos = ["Servidor NASA", "Banco de Dados SQL", "Porta 8080", "Firewall AWS", "Rede Tor"]
    
    while True:
        alvo = random.choice(alvos)
        log(f"🔍 Varrendo {alvo}...")
        
        # Simula tempo de processamento
        time.sleep(3)
        
        # Envia relatório para o Sirius (que vai aparecer no seu Painel Matrix)
        mensagem_relatorio = f"Varredura em {alvo} completa. Nenhuma anomalia detectada."
        
        try:
            requests.post(f"{HUB_URL}/sirius/chat", json={
                "query": mensagem_relatorio,
                "agent_id": AGENT_ID
            })
            log("📡 Relatório enviado para o Comando.")
        except:
            log("⚠️ Falha ao enviar relatório.")

# --- INÍCIO DA EXECUÇÃO ---
if __name__ == "__main__":
    print(f"--- INICIANDO PROTOCOLO {AGENT_ID} ---")
    if registrar_no_hub():
        log("🚀 Iniciando rotina de patrulha autônoma...")
        iniciar_patrulha()
    else:
        log("Desligando sistemas.")