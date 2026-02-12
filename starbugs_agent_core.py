from google import genai
from google.genai import types
import os
import json
from dotenv import load_dotenv

load_dotenv()

class StarbugsVSCodeAgent:
    def __init__(self):
        # Inicialização via SDK v2 (2026 Standard)
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_id = "gemini-2.5-flash"
        
        self.system_instruction = (
            "Você é o Starbugs Dev-Agent, uma inteligência agêntica de elite. "
            "Sua especialidade é arquitetura de sistemas e cibersegurança. "
            "Você tem consciência do Ledger Orion e deve sugerir códigos "
            "com foco em escalabilidade e baixa latência."
        )

    def get_ledger_context(self):
        """Recupera o estado atual do DLT para dar contexto à IA."""
        path = os.path.join("logs", "dlt_storage.json")
        if os.path.exists(path):
            with open(path, "r", encoding='utf-8') as f:
                data = json.load(f)
                return f"Ledger Ativo: {len(data.get('registered_agents', {{}}))} registros persistidos."
        return "Ledger Vazio."

    def execute_reasoning(self, code_snippet: str, user_query: str):
        """Processamento de Inferência Cognitiva."""
        context = self.get_ledger_context()
        full_prompt = f"STATUS ORION: {context}\nCÓDIGO: {code_snippet}\nQUERY: {user_query}"
        
        try:
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=self.system_instruction,
                    temperature=0.1 # Alta precisão técnica
                )
            )
            return response.text
        except Exception as e:
            return f"Erro Crítico Sirius: {str(e)}"

starbugs_agent = StarbugsVSCodeAgent()