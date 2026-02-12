from google import genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

class SiriusIntelligence:
    def __init__(self):
        # Novo SDK do Google para o Gemini 2.5 Flash
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_id = "gemini-2.5-flash"
        self.instruction = (
            "Você é o Agente Sirius da Starbugs Tech Hub. "
            "Sua comunicação é estritamente técnica (DeepMind/Google style). "
            "Mantenha respostas concisas sobre cibersegurança e DLT."
        )

    def get_context_from_ledger(self):
        path = os.path.join("logs", "dlt_storage.json")
        if os.path.exists(path):
            with open(path, "r", encoding='utf-8') as f:
                return json.dumps(json.load(f))
        return "Ledger vazio."

    def process_query(self, user_input: str):
        ledger_context = self.get_context_from_ledger()
        full_prompt = f"CONTEXTO DO LEDGER: {ledger_context}\n\nUSER_QUERY: {user_input}"
        
        try:
            # Interface simplificada do novo SDK
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=full_prompt,
                config={'system_instruction': self.instruction}
            )
            return response.text
        except Exception as e:
            return f"Erro de Inferência: {str(e)}"

sirius_brain = SiriusIntelligence()