from core.handshake import AgentHandshake, HandshakeError

orion_identity = {
    "id": "Orion-Observer-001",
    "role": "observer",
    "protocol_version": "1.0"
}

sirius_identity = {
    "id": "Sirius-Executor-001",
    "role": "executor",
    "protocol_version": "1.0"
}

try:
    session = AgentHandshake.perform(orion_identity, sirius_identity)
    print("\n✅ HANDSHAKE REALIZADO COM SUCESSO")
    print(session)
except HandshakeError as e:
    print("\n❌ HANDSHAKE FALHOU")
    print(e)
