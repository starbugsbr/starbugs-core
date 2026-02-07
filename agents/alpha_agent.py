import sys
import os

# Ajuste para achar a pasta core
raiz = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if raiz not in sys.path:
    sys.path.insert(0, raiz)

from core.handshake import realizar_handshake
from core.intel import StarbugIntel 

def modo_operacional():
    print("\n\033[1;36m🤖 [AGENTE ALPHA]:\033[0m Upgrade de inteligência detectado.")
    
    if realizar_handshake():
        intel = StarbugIntel()
        print("\033[1;32m>>> CÉREBRO GEMINI: ONLINE <<<\033[0m")
        
        while True:
            pergunta = input("\n\033[1;33m[ALPHA-CMD]: O que deseja analisar? (ou 'sair'): \033[0m")
            if pergunta.lower() == 'sair':
                break
            
            resposta = intel.processar_comando(pergunta)
            print(f"\n\033[1;34m[RESPOSTA DO AGENTE]:\033[0m\n{resposta}")

if __name__ == "__main__":
    modo_operacional()