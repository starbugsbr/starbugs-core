import asyncio
import httpx
import time
from security_core import encrypt_data

# URL do nosso Command Center da Starbugs
BASE_URL = "http://127.0.0.1:8000"

async def register_fake_agent(client, agent_id):
    public_key_raw = f"key_secret_starbugs_{agent_id}"
    
    # CRIPTOGRAFANDO antes de enviar
    encrypted_key = encrypt_data(public_key_raw)
    
    payload = {
        "agent_id": f"agent_stress_{agent_id}",
        "public_key": encrypted_key 
    }
    
    headers = {"x-starbugs-token": "nova-era-starbugs-2026"}
    
    try:
        response = await client.post(f"{BASE_URL}/agent/register", json=payload, headers=headers)
        return response.status_code
    except Exception as e:
        return f"Error: {e}"

async def run_stress_test(total_requests):
    print(f"🔥 Iniciando bombardeio: {total_requests} requisições simultâneas...")
    start_time = time.perf_counter()
    
    async with httpx.AsyncClient() as client:
        tasks = [register_fake_agent(client, i) for i in range(total_requests)]
        results = await asyncio.gather(*tasks)
    
    end_time = time.perf_counter()
    duration = end_time - start_time
    
    success_count = results.count(200)
    print(f"\n--- RELATÓRIO DE MISSÃO ---")
    print(f"✅ Sucessos: {success_count}")
    print(f"❌ Falhas: {len(results) - success_count}")
    print(f"⏱️ Tempo total: {duration:.2f} segundos")
    print(f"🚀 Performance: {total_requests / duration:.2f} req/s")

if __name__ == "__main__":
    # Ajuste o número de disparos aqui
    asyncio.run(run_stress_test(100))