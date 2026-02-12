import hashlib
import json
import os
from datetime import datetime

class SimulatedDLT:
    def __init__(self):
        # Garantindo que o caminho aponte para a pasta de logs do projeto
        self.storage_path = os.path.join("logs", "dlt_storage.json")
        self.registered_agents = {}
        self.reconfiguration_logs = []
        
        # Carrega o backup se ele existir
        self._load_from_disk()

    def _save_to_disk(self):
        """Persiste o estado atual para evitar perda de dados."""
        try:
            # Garante que a pasta 'logs' existe
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            data = {
                "registered_agents": self.registered_agents,
                "reconfiguration_logs": self.reconfiguration_logs
            }
            with open(self.storage_path, "w", encoding='utf-8') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"❌ [DLT]: Erro de gravação no disco: {e}")

    def _load_from_disk(self):
        """Recupera o histórico da Starbugs Tech Hub."""
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r", encoding='utf-8') as f:
                    data = json.load(f)
                    self.registered_agents = data.get("registered_agents", {})
                    self.reconfiguration_logs = data.get("reconfiguration_logs", [])
                print(f"📂 [DLT]: {len(self.registered_agents)} agentes recuperados do backup.")
            except Exception as e:
                print(f"⚠️ [DLT]: Falha ao ler backup: {e}")

    def register_agent(self, agent_id, public_key):
        if agent_id in self.registered_agents:
            return False
        
        key_hash = hashlib.sha256(public_key.encode()).hexdigest()
        self.registered_agents[agent_id] = key_hash
        
        # Registro de log temporal
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event": "agent_registration",
            "agent_id": agent_id,
            "hash_snippet": key_hash[:8]
        }
        self.reconfiguration_logs.append(log_entry)
        
        # Salva imediatamente após a alteração
        self._save_to_disk()
        return True