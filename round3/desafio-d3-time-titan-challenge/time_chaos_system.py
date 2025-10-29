# time_chaos_system.py - CONTINUUM ROMPIDO!
import time
import asyncio
from datetime import datetime, timezone
import uuid
import random
import json
from threading import Thread
import queue

class TimeTitanChaos:
    def __init__(self):
        # PROBLEMA 1: Sistemas em fusos diferentes
        self.servers = {
            "us-east": {
                "timezone": "America/New_York", 
                "delay": 0.1,
                "clock_skew": 0,  # segundos de diferença
                "location": "Virginia"
            },
            "europe": {
                "timezone": "Europe/London", 
                "delay": 0.3,
                "clock_skew": -2,  # 2 segundos atrás
                "location": "London"
            }, 
            "asia": {
                "timezone": "Asia/Tokyo", 
                "delay": 0.5,
                "clock_skew": 5,  # 5 segundos à frente
                "location": "Tokyo"
            }
        }
        self.event_queue = []
        self.logical_clock = 0
        
    async def process_distributed_event(self, event_data):
        # PROBLEMA 2: Eventos chegam fora de ordem
        # PROBLEMA 3: Timestamps inconsistentes
        # PROBLEMA 4: Race conditions entre servidores
        
        print(f"\n⏰ Processando evento distribuído: {event_data}")
        
        events = []
        tasks = []
        
        for server_name, config in self.servers.items():
            task = self.simulate_server_processing(server_name, config, event_data)
            tasks.append(task)
        
        # Aguardar todos os servidores processarem
        server_events = await asyncio.gather(*tasks)
        
        for event in server_events:
            events.append(event)
            self.event_queue.append(event)
        
        # PROBLEMA 5: Como ordenar eventos que chegaram fora de ordem?
        # PROBLEMA 6: Como detectar se perdemos algum evento?
        # PROBLEMA 7: Como resolver conflitos de timestamp?
        
        print(f"📊 Eventos recebidos: {len(events)}")
        for event in events:
            print(f"  {event['server']}: {event['timestamp']} (delay: {event['network_delay']}ms)")
        
        return events
    
    async def simulate_server_processing(self, server_name, config, event_data):
        # Simula delay de rede diferente para cada servidor
        network_delay = config["delay"] + random.uniform(0, 0.2)
        await asyncio.sleep(network_delay)
        
        # PROBLEMA: Clock skew diferente em cada servidor
        now = datetime.now()
        skewed_time = now.timestamp() + config["clock_skew"]
        skewed_datetime = datetime.fromtimestamp(skewed_time)
        
        # Incrementar logical clock (mas sem coordenação!)
        self.logical_clock += 1
        
        event = {
            "id": str(uuid.uuid4()),
            "server": server_name,
            "location": config["location"],
            "timestamp": skewed_datetime.isoformat(),  # PROBLEMA!
            "logical_clock": self.logical_clock,
            "data": event_data,
            "sequence": len(self.event_queue),  # PROBLEMA!
            "network_delay": round(network_delay * 1000),  # ms
            "clock_skew": config["clock_skew"]
        }
        
        # Simular falha ocasional
        if random.random() < 0.1:  # 10% chance de falha
            print(f"💥 {server_name} falhou durante processamento!")
            event["status"] = "failed"
        else:
            event["status"] = "success"
            
        return event
    
    def resolve_timeline(self, events):
        # PROBLEMA 8: Ordenação simples por timestamp não funciona!
        # Diferentes fusos, delays de rede, clocks dessincronizados
        print(f"\n🔧 Tentando resolver timeline com {len(events)} eventos...")
        
        # Ordenação ingênua por timestamp (VAI FALHAR!)
        try:
            events_copy = events.copy()
            events_copy.sort(key=lambda e: e["timestamp"])
            
            print("📋 Timeline 'resolvida' (INCORRETA):")
            for i, event in enumerate(events_copy):
                print(f"  {i+1}. {event['server']} | {event['timestamp']} | Clock: {event['logical_clock']}")
            
            return events_copy
        except Exception as e:
            print(f"💥 Falha ao resolver timeline: {e}")
            return events  # Retorna eventos sem ordenação
    
    def detect_causality_violations(self, events):
        """Detectar quando evento B chegou antes do evento A que o causou"""
        violations = []
        
        for i, event_a in enumerate(events):
            for j, event_b in enumerate(events):
                if i != j:
                    # Se event_a deveria ter acontecido antes de event_b
                    # mas o timestamp de event_b é menor...
                    if (event_a.get("causes") == event_b.get("id") and 
                        event_a["timestamp"] > event_b["timestamp"]):
                        violations.append({
                            "type": "causality_violation",
                            "cause": event_a,
                            "effect": event_b,
                            "problem": "Effect arrived before cause"
                        })
        
        return violations
    
    def simulate_network_partition(self, duration=2):
        """Simular partição de rede (Europa fica offline)"""
        print(f"\n🌐 SIMULANDO PARTIÇÃO DE REDE - Europa offline por {duration}s")
        
        # Desabilitar temporariamente o servidor europeu
        europe_config = self.servers["europe"]
        original_delay = europe_config["delay"]
        
        # Fazer Europa "desaparecer"
        europe_config["delay"] = float('inf')  # Delay infinito = offline
        
        async def restore_europe():
            await asyncio.sleep(duration)
            europe_config["delay"] = original_delay
            print("🌐 Europa volta online!")
        
        # Restaurar após o tempo especificado
        asyncio.create_task(restore_europe())

# Cenários de teste épicos
async def test_causality_problem():
    """PROBLEMA DA CAUSALIDADE: Evento A causa Evento B, mas B chega antes de A"""
    print("\n🧪 TESTE 1: PROBLEMA DA CAUSALIDADE")
    print("=" * 50)
    
    chaos = TimeTitanChaos()
    
    # Evento A: Usuário faz compra
    events_a = await chaos.process_distributed_event({
        "type": "purchase",
        "user_id": 123,
        "product_id": 456,
        "amount": 99.99
    })
    
    # Pequeno delay
    await asyncio.sleep(0.1)
    
    # Evento B: Sistema envia email de confirmação (causado por A)
    events_b = await chaos.process_distributed_event({
        "type": "email_sent",
        "user_id": 123,
        "email_type": "purchase_confirmation",
        "triggered_by": "purchase"  # Causado pelo evento anterior
    })
    
    all_events = events_a + events_b
    timeline = chaos.resolve_timeline(all_events)
    
    print("\n📊 RESULTADO: Timeline pode estar fora de ordem causal!")

async def test_clock_skew():
    """PROBLEMA DO CLOCK SKEW: Servidor da Ásia está 5 segundos à frente"""
    print("\n🧪 TESTE 2: PROBLEMA DO CLOCK SKEW")
    print("=" * 50)
    
    chaos = TimeTitanChaos()
    
    # Evento simultâneo processado por todos os servidores
    events = await chaos.process_distributed_event({
        "type": "simultaneous_update",
        "resource": "shared_counter",
        "operation": "increment"
    })
    
    print(f"\n⏰ Diferenças de timestamp para evento simultâneo:")
    timestamps = [datetime.fromisoformat(e["timestamp"]) for e in events]
    min_time = min(timestamps)
    
    for event in events:
        event_time = datetime.fromisoformat(event["timestamp"])
        diff = (event_time - min_time).total_seconds()
        print(f"  {event['server']}: +{diff:.1f}s (skew: {event['clock_skew']}s)")

async def test_race_condition():
    """PROBLEMA DO RACE CONDITION: Dois usuários editam mesmo documento"""
    print("\n🧪 TESTE 3: PROBLEMA DO RACE CONDITION")
    print("=" * 50)
    
    chaos = TimeTitanChaos()
    
    # Simular duas edições concorrentes
    task1 = chaos.process_distributed_event({
        "type": "document_edit",
        "document_id": "doc_123",
        "user_id": "user_1",
        "content": "Versão do Usuário 1",
        "edit_timestamp": datetime.now().isoformat()
    })
    
    task2 = chaos.process_distributed_event({
        "type": "document_edit", 
        "document_id": "doc_123",
        "user_id": "user_2", 
        "content": "Versão do Usuário 2",
        "edit_timestamp": datetime.now().isoformat()
    })
    
    # Executar concorrentemente
    events1, events2 = await asyncio.gather(task1, task2)
    
    all_events = events1 + events2
    timeline = chaos.resolve_timeline(all_events)
    
    print(f"\n⚔️  CONFLITO: Duas versões do mesmo documento!")
    print("Qual versão deveria vencer? Como resolver?")

async def test_network_partition():
    """PROBLEMA DA REDE PARTICIONADA: Europa fica offline"""
    print("\n🧪 TESTE 4: PROBLEMA DA REDE PARTICIONADA")
    print("=" * 50)
    
    chaos = TimeTitanChaos()
    
    # Causar partição de rede
    chaos.simulate_network_partition(duration=2)
    
    # Tentar processar evento durante a partição
    try:
        events = await chaos.process_distributed_event({
            "type": "critical_update",
            "requires_all_servers": True,
            "data": "Dados críticos que precisam ser replicados"
        })
        
        print(f"📊 Apenas {len([e for e in events if e['status'] == 'success'])} servidores responderam")
        print("💀 DADOS PERDIDOS OU INCONSISTENTES!")
        
    except Exception as e:
        print(f"💥 Falha total: {e}")

async def run_all_chaos_tests():
    """Executar todos os testes de caos temporal"""
    print("🌌 INICIANDO TESTES DE CAOS TEMPORAL")
    print("🦴 O Titã do Tempo distorceu a realidade!")
    print("=" * 60)
    
    await test_causality_problem()
    await asyncio.sleep(1)
    
    await test_clock_skew()
    await asyncio.sleep(1)
    
    await test_race_condition()
    await asyncio.sleep(1)
    
    await test_network_partition()
    
    print("\n💀 CONTINUUM ESPAÇO-TEMPORAL PERMANECE ROMPIDO!")
    print("Apenas um mestre do tempo pode restaurar a ordem...")

if __name__ == "__main__":
    asyncio.run(run_all_chaos_tests())
