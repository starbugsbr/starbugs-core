import os
import datetime
from fastapi import FastAPI, HTTPException, Header, Depends, WebSocket
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import BaseModel
from typing import Optional, List

# --- Módulos Starbugs ---
from security_core import decrypt_data
from orion_test import SimulatedDLT
from sirius_brain import sirius_brain

try:
    from starbugs_agent_core import starbugs_agent 
except ImportError:
    starbugs_agent = None

# --- GERENCIADOR DE CONEXÕES (A TORRE DE RÁDIO) ---
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        # Envia a mensagem para TODAS as telas conectadas
        for connection in self.active_connections:
            await connection.send_text(message)

# Instanciamos a torre globalmente
manager = ConnectionManager()

# --- CORE SETUP ---
app = FastAPI(
    title="Starbugs Hub v7.0",
    description="Sistema Operacional de Agentes Autônomos - Starbugs Tech Hub",
    version="7.0.1"
)

dlt_core = SimulatedDLT()
STARBUGS_ACCESS_TOKEN = "nova-era-starbugs-2026"

# --- MODELOS DE DADOS ---
class AgentRegistration(BaseModel):
    agent_id: str
    public_key: str

class InteractionRequest(BaseModel):
    query: str
    code: Optional[str] = "Terminal input"
    agent_id: Optional[str] = "sirius-default"

# --- ENDPOINTS ---

@app.get("/", response_class=HTMLResponse)
async def system_hud():
    """
    Dashboard visual com conexão WebSocket para monitoramento em Tempo Real.
    """
    agents = dlt_core.registered_agents
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
        <head>
            <title>Starbugs Tech Hub - Mission Control</title>
            <style>
                body {{ background-color: #0d1117; color: #00ff41; font-family: 'Courier New', monospace; padding: 20px; }}
                h1 {{ border-bottom: 2px solid #00ff41; padding-bottom: 10px; }}
                .status-box {{ border: 1px solid #30363d; padding: 15px; margin-bottom: 20px; border-radius: 5px; }}
                #log-terminal {{ 
                    background-color: #000; 
                    border: 1px solid #00ff41; 
                    height: 300px; 
                    overflow-y: scroll; 
                    padding: 10px; 
                    margin-top: 10px;
                    box-shadow: 0 0 10px rgba(0, 255, 65, 0.2);
                }}
                .log-entry {{ margin-bottom: 5px; opacity: 0.8; }}
                input, button {{ 
                    background: #161b22; 
                    color: #fff; 
                    border: 1px solid #30363d; 
                    padding: 10px; 
                    margin-top: 10px; 
                    font-family: monospace;
                }}
                button:hover {{ background: #238636; cursor: pointer; }}
            </style>
        </head>
        <body>
            <h1>👾 STARBUGS HUB: MISSION CONTROL</h1>
            
            <div class="status-box">
                <h3>STATUS DO SISTEMA: <span style="color:#238636">ONLINE</span></h3>
                <p>Agentes Ativos: {len(agents)}</p>
                <p>Protocolo de Segurança: ATIVO</p>
                <p>WebSocket: <span id="ws-status" style="color:orange">CONECTANDO...</span></p>
            </div>

            <div class="status-box">
                <h3>📡 TERMINAL DE COMANDO (REAL-TIME)</h3>
                <input type="text" id="cmdInput" placeholder="Digite um comando para a rede..." style="width: 70%;">
                <button onclick="enviarComando()">ENVIAR PACOTE</button>
                
                <div id="log-terminal">
                    <div class="log-entry">> Inicializando monitoramento de rede...</div>
                    <div class="log-entry">> Aguardando conexão segura...</div>
                </div>
            </div>

            <script>
                var ws = new WebSocket("ws://localhost:8000/ws/logs");
                var terminal = document.getElementById('log-terminal');
                var statusLabel = document.getElementById('ws-status');

                ws.onopen = function() {{
                    statusLabel.innerHTML = "CONECTADO 🟢";
                    statusLabel.style.color = "#00ff41";
                    log(">> Conexão WebSocket estabelecida com sucesso.");
                }};

                ws.onmessage = function(event) {{
                    log(">> RECEBIDO: " + event.data);
                }};

                ws.onclose = function() {{
                    statusLabel.innerHTML = "DESCONECTADO 🔴";
                    statusLabel.style.color = "red";
                    log(">> Conexão perdida com o servidor.");
                }};

                function enviarComando() {{
                    var input = document.getElementById("cmdInput");
                    var texto = input.value;
                    if(texto) {{
                        ws.send(texto); // Envia para o Python
                        log(">> ENVIADO: " + texto);
                        input.value = "";
                    }}
                }}

                function log(mensagem) {{
                    var entry = document.createElement("div");
                    entry.className = "log-entry";
                    entry.innerText = mensagem;
                    terminal.appendChild(entry);
                    terminal.scrollTop = terminal.scrollHeight; // Auto-scroll
                }}
            </script>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.post("/sirius/chat")
async def sirius_interaction(request: InteractionRequest):
    """Rota direta para o cérebro Sirius com TRANSMISSÃO EM TEMPO REAL."""
    # --- ROTA DE RECRUTAMENTO DE AGENTES ---
@app.post("/agent/register")
async def register_agent(data: AgentRegistration):
    """
    Endpoint para novos agentes se conectarem à malha da Starbugs.
    """
    # 1. Registra o agente no DLT (Banco de Dados em Memória)
    dlt_core.registered_agents[data.agent_id] = data.public_key
    
    # 2. AVISA NO PAINEL (Matrix Effect)
    # Isso vai fazer aparecer um aviso verde na sua tela preta
    log_msg = f"🆕 [NETWORK] Novo Nó Conectado: {data.agent_id} | ID: {data.public_key[:8]}..."
    
    if 'manager' in globals():
        await manager.broadcast(log_msg)
        
    return {
        "status": "Acesso Concedido", 
        "agent_count": len(dlt_core.registered_agents)
    }
    
    # 1. Processa a inteligência
    response = sirius_brain.process_query(request.query)
    
    # 2. AVISA NO PAINEL (O Efeito Matrix)
    log_msg = f" >> [SIRIUS] Processando: '{request.query}' | Resposta: '{response[:30]}...'"
    
    if 'manager' in globals():
        await manager.broadcast(log_msg)
    
    return {
        "agent": "Sirius v1",
        "response": response,
        "timestamp": datetime.datetime.now().isoformat()
    }

@app.post("/agent/vscode/query")
async def vscode_agent_interaction(request: InteractionRequest):
    """
    Rota híbrida: Tenta usar o Agente Avançado,
    se falhar, faz fallback para o Sirius Brain.
    """
    query = request.query
    code_snippet = request.code

    if not starbugs_agent:
        print(f"[ALERTA] Starbugs Agent Offline. Usando Sirius Brain para: {query}")
        response = sirius_brain.process_query(query)
        used_agent = "Sirius (Fallback)"
    else:
        response = starbugs_agent.execute_reasoning(code_snippet, query)
        used_agent = "Starbugs Agent Core"

    return {
        "agent_used": used_agent,
        "response": response
    }

@app.post("/reset-state")
async def reset_ledger_state():
    """Reseta o DLT (Ledger) e limpa a memória de agentes."""
    try:
        if os.path.exists(dlt_core.storage_path):
            os.remove(dlt_core.storage_path)
            print("[SISTEMA] Arquivo de Ledger deletado com sucesso.")
        
        dlt_core.registered_agents = {}
        return RedirectResponse(url="/", status_code=303)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Falha ao resetar estado: {str(e)}")

# --- WEBSOCKETS ENDPOINT ---
@app.websocket("/ws/logs")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # 1. Recebe o texto digitado no Dashboard
            data = await websocket.receive_text()
            
            # 2. Processador de Comandos (CLI)
            if data == "/status":
                # Simula checagem de sistema
                msg = f"[SYSTEM] CPU: 12% | RAM: 3.4GB | AGENTES: {len(dlt_core.registered_agents)} | DISCO: OK"
                await manager.broadcast(msg)
                
            elif data == "/clear":
                # Manda um comando especial que o JavaScript poderia interpretar (futuro)
                # Por enquanto, apenas avisa
                await manager.broadcast("[SYSTEM] Limpeza de logs solicitada...")

            elif data.startswith("/broadcast"):
                # Comando: /broadcast AVISO GERAL
                aviso = data.replace("/broadcast", "").strip()
                await manager.broadcast(f"🚨 [ALERTA GERAL] {aviso.upper()} 🚨")
                
            else:
                # Comando desconhecido ou chat normal
                await manager.broadcast(f"[CMD] Usuário diz: {data}")
                
    except Exception:
        manager.disconnect(websocket)