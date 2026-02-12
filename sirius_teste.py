from __future__ import annotations

import random
import time
import hashlib
import json
import logging
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Tuple, Optional

# ======================================================
# CONFIGURAÇÃO DE LOG
# ======================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("StarBugs")

# ======================================================
# ENUMS & CONSTANTES
# ======================================================

class ObservationIntensity(Enum):
    NORMAL = "normal"
    DETAILED = "detailed"


MAX_FLOW_HISTORY = 100
DEFAULT_ANOMALY_THRESHOLD = 0.8
DETAILED_ANOMALY_THRESHOLD = 0.6

# ======================================================
# DATA MODELS
# ======================================================

@dataclass(frozen=True)
class FlowData:
    timestamp: str
    latency_ms: float
    throughput_mbps: float
    error_rate_percent: float
    agent_interactions_per_sec: int
    cpu_usage_percent: float
    observation_intensity: str

    def deterministic_hash(self) -> str:
        payload = json.dumps(self.__dict__, sort_keys=True)
        return hashlib.sha256(payload.encode()).hexdigest()

# ======================================================
# DLT SIMULADO
# ======================================================

class SimulatedDLT:
    def __init__(self) -> None:
        self.registered_agents: Dict[str, str] = {}
        self.flow_data_hashes: List[Dict] = []

    def register_agent(self, agent_id: str, public_key: str) -> bool:
        if agent_id in self.registered_agents:
            logger.warning(f"DLT | Agente {agent_id} já registrado")
            return False

        key_hash = hashlib.sha256(public_key.encode()).hexdigest()
        self.registered_agents[agent_id] = key_hash
        logger.info(f"DLT | Agente {agent_id} registrado ({key_hash[:8]}...)")
        return True

    def record_flow_hash(self, agent_id: str, data_hash: str) -> bool:
        if agent_id not in self.registered_agents:
            logger.error(f"DLT | Tentativa não autorizada por {agent_id}")
            return False

        self.flow_data_hashes.append({
            "agent_id": agent_id,
            "data_hash": data_hash,
            "timestamp": datetime.utcnow().isoformat()
        })
        return True

# ======================================================
# SIMULAÇÃO DE WASM
# ======================================================

def simulate_wasm_execution(agent_id: str, fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except Exception as exc:
        logger.exception(f"{agent_id} | WASM execution failed: {exc}")
        return None

# ======================================================
# AGENTE SIRIUS
# ======================================================

class SiriusAgent:
    def __init__(self, agent_id: str, dlt: SimulatedDLT) -> None:
        self.agent_id = agent_id
        self.dlt = dlt
        self.public_key = f"STARBUGS_KEY_{agent_id}_{random.randint(1000, 9999)}"

        self.is_authenticated = False
        self.intensity = ObservationIntensity.NORMAL
        self.anomaly_threshold = DEFAULT_ANOMALY_THRESHOLD

        self.flow_history: List[FlowData] = []
        self.anomalies_detected = 0

        logger.info(f"SIRIUS | {self.agent_id} inicializando")
        self._authenticate()

    # -------------------------
    # AUTH
    # -------------------------

    def _authenticate(self) -> None:
        self.is_authenticated = self.dlt.register_agent(
            self.agent_id, self.public_key
        )

    # -------------------------
    # FLOW GENERATION
    # -------------------------

    def _generate_flow(self) -> FlowData:
        latency = random.uniform(20, 150)
        error_rate = random.uniform(0.01, 0.5)

        if random.random() < 0.05:
            latency *= random.uniform(2, 5)
            error_rate *= random.uniform(5, 10)
            logger.warning(f"{self.agent_id} | Anomalia injetada")

        return FlowData(
            timestamp=datetime.utcnow().isoformat(),
            latency_ms=latency,
            throughput_mbps=random.uniform(50, 1000),
            error_rate_percent=error_rate,
            agent_interactions_per_sec=random.randint(5, 50),
            cpu_usage_percent=random.uniform(10, 80),
            observation_intensity=self.intensity.value,
        )

    # -------------------------
    # ANALYSIS
    # -------------------------

    def _analyze(self, flow: FlowData) -> Tuple[bool, Optional[str]]:
        self.flow_history.append(flow)
        if len(self.flow_history) > MAX_FLOW_HISTORY:
            self.flow_history.pop(0)

        score = 0.0
        if flow.latency_ms > 300:
            score += 0.4
        if flow.error_rate_percent > 2.0:
            score += 0.5
        if flow.cpu_usage_percent > 90:
            score += 0.3

        if score >= self.anomaly_threshold:
            self.anomalies_detected += 1
            logger.error(
                f"{self.agent_id} | Anomalia detectada (score={score:.2f})"
            )
            return True, f"High latency/error detected ({score:.2f})"

        return False, None

    # -------------------------
    # ADAPTATION
    # -------------------------

    def _adjust_intensity(self, anomaly: bool) -> None:
        if anomaly and self.intensity == ObservationIntensity.NORMAL:
            self.intensity = ObservationIntensity.DETAILED
            self.anomaly_threshold = DETAILED_ANOMALY_THRESHOLD
            logger.info(f"{self.agent_id} | Intensidade DETAILED")

        elif not anomaly and self.intensity == ObservationIntensity.DETAILED:
            self.intensity = ObservationIntensity.NORMAL
            self.anomaly_threshold = DEFAULT_ANOMALY_THRESHOLD
            self.anomalies_detected = 0
            logger.info(f"{self.agent_id} | Intensidade NORMAL")

    # -------------------------
    # ACTION
    # -------------------------

    def _trigger_action(self, message: str) -> None:
        logger.warning(f"{self.agent_id} | Ação autônoma: {message}")
        action_hash = hashlib.sha256(message.encode()).hexdigest()
        self.dlt.record_flow_hash(self.agent_id, action_hash)

    # -------------------------
    # MAIN LOOP
    # -------------------------

    def observe_and_act(self) -> None:
        if not self.is_authenticated:
            logger.error(f"{self.agent_id} | Não autenticado")
            return

        flow = simulate_wasm_execution(self.agent_id, self._generate_flow)
        if not flow:
            return

        self.dlt.record_flow_hash(self.agent_id, flow.deterministic_hash())

        logger.info(
            f"{self.agent_id} | "
            f"Latency={flow.latency_ms:.1f}ms | "
            f"Throughput={flow.throughput_mbps:.1f}Mbps | "
            f"Error={flow.error_rate_percent:.2f}%"
        )

        anomaly, msg = simulate_wasm_execution(
            self.agent_id, self._analyze, flow
        )

        simulate_wasm_execution(self.agent_id, self._adjust_intensity, anomaly)

        if anomaly and msg:
            simulate_wasm_execution(self.agent_id, self._trigger_action, msg)

    def run(self, cycles: int = 10) -> None:
        logger.info(f"SIRIUS | Iniciando simulação ({cycles} ciclos)")
        for _ in range(cycles):
            self.observe_and_act()
            time.sleep(random.uniform(0.5, 1.5))

# ======================================================
# ENTRYPOINT
# ======================================================

if __name__ == "__main__":
    logger.info("StarBugs Tech Hub | Boot")

    dlt = SimulatedDLT()
    sirius = SiriusAgent("Sirius-Alpha-001", dlt)
    sirius.run(cycles=15)

    logger.info(f"DLT | Registros: {len(dlt.flow_data_hashes)}")
