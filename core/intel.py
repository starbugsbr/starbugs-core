import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

class StarbugIntel:
    def __init__(self):
        # 1. Segurança da Chave
        api_key = os.getenv("GEMINI_API_KEY")
        
        if not api_key:
            print("❌ [ERRO CRÍTICO]: A variável 'GEMINI_API_KEY' não foi encontrada no .env!")
            sys.exit(1)

        genai.configure(api_key=api_key)

        # 2. Persona do Sistema
        system_instruction = (
            "Você é o Agente Alpha, a inteligência oficial da Starbugs Tech Hub. "
            "Responda de forma técnica, hacker e futurista. "
            "Seja direto, use gírias de dev e foque em escalabilidade."
        )

        # 3. Lista de Elite (Sem sucata velha)
        modelos_para_testar = [
            'gemini-3-flash-preview', # Prioridade Máxima: Velocidade
            'gemini-3-pro-preview',   # Prioridade Secundária: Inteligência
            'gemini-2.0-flash'        # O último fallback aceitável (até Março/2026)
        ]
        
        self.model = None
        
        print("\n🔎 [SISTEMA]: Inicializando varredura de motores Gemini 3...")
        
        for nome_modelo in modelos_para_testar:
            try:
                # Tenta acoplar o modelo
                modelo_teste = genai.GenerativeModel(
                    model_name=nome_modelo,
                    system_instruction=system_instruction
                )
                
                # Teste de ignição (Ping) para garantir que a API aceita
                modelo_teste.generate_content("Ping")
                
                self.model = modelo_teste
                print(f"🚀 [SUCESSO]: Motor **{nome_modelo}** acoplado e operante!")
                break
            except Exception:
                # Se der erro, tenta o próximo da lista silenciosamente
                continue
        
        if self.model is None:
            print("❌ [FALHA TOTAL]: Nenhum motor de ponta disponível.")
            print("⚠️ [DIAGNÓSTICO]: Verifique se sua chave tem acesso ao 'Gemini 3 Preview'.")
            sys.exit(1)

    def processar_comando(self, prompt_usuario):
        print("🧠 [INTEL]: Processando dados...")
        try:
            response = self.model.generate_content(prompt_usuario)
            return response.text
        except Exception as e:
            return f"❌ [ERRO DE EXECUÇÃO]: {str(e)}"