# quantum_data_sync.py - REALIDADE FRAGMENTADA!
import psycopg2  # PostgreSQL (Dimensão Relacional)
import pymongo   # MongoDB (Dimensão Document)
import neo4j     # Neo4j (Dimensão Graph)
import asyncio
import json
from datetime import datetime
import uuid

class QuantumDataDestroyer:
    def __init__(self):
        # PROBLEMA 1: Três conexões independentes sem orquestração
        try:
            self.pg_conn = psycopg2.connect(
                host="localhost",
                database="quantum_db",
                user="postgres", 
                password="password123"
            )
            print("✅ PostgreSQL conectado (Dimensão Relacional)")
        except Exception as e:
            print(f"❌ PostgreSQL falhou: {e}")
            self.pg_conn = None
            
        try:
            self.mongo_client = pymongo.MongoClient("mongodb://localhost:27017/")
            self.mongo_db = self.mongo_client.quantum_db
            print("✅ MongoDB conectado (Dimensão Document)")
        except Exception as e:
            print(f"❌ MongoDB falhou: {e}")
            self.mongo_client = None
            
        try:
            self.neo4j_driver = neo4j.GraphDatabase.driver(
                "bolt://localhost:7687", 
                auth=("neo4j", "password123")
            )
            print("✅ Neo4j conectado (Dimensão Graph)")
        except Exception as e:
            print(f"❌ Neo4j falhou: {e}")
            self.neo4j_driver = None
    
    def sync_user_data(self, user_id):
        """
        PROBLEMA 2: Sem transação distribuída
        PROBLEMA 3: Dados podem ficar inconsistentes
        PROBLEMA 4: Sem rollback se uma operação falha
        """
        print(f"\n🌀 Sincronizando dados do usuário {user_id} entre dimensões...")
        
        try:
            # Dimensão SQL: Dados estruturados
            user_sql = self.get_user_from_postgres(user_id)
            print(f"📊 SQL: {user_sql}")
            
            # Dimensão NoSQL: Preferências flexíveis  
            user_prefs = self.get_user_from_mongo(user_id)
            print(f"📄 NoSQL: {user_prefs}")
            
            # Dimensão Graph: Relacionamentos sociais
            user_network = self.get_user_from_neo4j(user_id)
            print(f"🕸️  Graph: {user_network}")
            
            # PROBLEMA 5: Como manter tudo sincronizado?
            # PROBLEMA 6: E se um banco estiver fora do ar?
            # PROBLEMA 7: Como detectar conflitos de dados?
            
            return {
                "user_id": user_id,
                "profile": user_sql,
                "preferences": user_prefs, 
                "social": user_network,
                "sync_timestamp": datetime.now().isoformat(),
                "status": "fragmentado"  # Realidade ainda fragmentada!
            }
            
        except Exception as e:
            print(f"💥 Falha quântica na sincronização: {e}")
            return None
    
    def get_user_from_postgres(self, user_id):
        """Buscar dados estruturados do usuário"""
        if not self.pg_conn:
            raise Exception("PostgreSQL não disponível")
            
        cursor = self.pg_conn.cursor()
        cursor.execute("""
            SELECT id, name, email, created_at, updated_at 
            FROM users WHERE id = %s
        """, (user_id,))
        
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0],
                "name": row[1], 
                "email": row[2],
                "created_at": row[3].isoformat() if row[3] else None,
                "updated_at": row[4].isoformat() if row[4] else None
            }
        return None
    
    def get_user_from_mongo(self, user_id):
        """Buscar preferências flexíveis do usuário"""
        if not self.mongo_client:
            raise Exception("MongoDB não disponível")
            
        collection = self.mongo_db.user_preferences
        prefs = collection.find_one({"user_id": user_id})
        
        if prefs:
            prefs['_id'] = str(prefs['_id'])  # Converter ObjectId para string
            return prefs
        return None
    
    def get_user_from_neo4j(self, user_id):
        """Buscar rede social do usuário"""
        if not self.neo4j_driver:
            raise Exception("Neo4j não disponível")
            
        with self.neo4j_driver.session() as session:
            result = session.run("""
                MATCH (u:User {id: $user_id})
                OPTIONAL MATCH (u)-[r:FOLLOWS]->(f:User)
                RETURN u, collect(f.id) as following
            """, user_id=user_id)
            
            record = result.single()
            if record:
                user = record["u"]
                return {
                    "id": user["id"],
                    "name": user.get("name"),
                    "following": record["following"],
                    "followers_count": user.get("followers_count", 0)
                }
        return None
    
    def update_across_dimensions(self, user_id, changes):
        """
        PROBLEMA 8: Atualização em cascata sem garantias
        Se PostgreSQL aceita mas MongoDB falha = CAOS!
        """
        print(f"\n⚡ Atualizando usuário {user_id} em múltiplas dimensões...")
        print(f"Mudanças: {changes}")
        
        results = []
        
        # Tentar atualizar PostgreSQL
        if "email" in changes and self.pg_conn:
            try:
                cursor = self.pg_conn.cursor()
                cursor.execute("""
                    UPDATE users SET email = %s, updated_at = NOW() 
                    WHERE id = %s
                """, (changes["email"], user_id))
                self.pg_conn.commit()
                results.append({"postgres": "success"})
                print("✅ PostgreSQL atualizado")
            except Exception as e:
                results.append({"postgres": f"error: {e}"})
                print(f"❌ PostgreSQL falhou: {e}")
        
        # Tentar atualizar MongoDB
        if "preferences" in changes and self.mongo_client:
            try:
                collection = self.mongo_db.user_preferences
                collection.update_one(
                    {"user_id": user_id},
                    {"$set": {
                        "preferences": changes["preferences"],
                        "updated_at": datetime.now()
                    }},
                    upsert=True
                )
                results.append({"mongodb": "success"})
                print("✅ MongoDB atualizado")
            except Exception as e:
                results.append({"mongodb": f"error: {e}"})
                print(f"❌ MongoDB falhou: {e}")
        
        # Tentar atualizar Neo4j
        if "follows" in changes and self.neo4j_driver:
            try:
                with self.neo4j_driver.session() as session:
                    for follow_id in changes["follows"]:
                        session.run("""
                            MATCH (u:User {id: $user_id}), (f:User {id: $follow_id})
                            MERGE (u)-[r:FOLLOWS]->(f)
                            SET r.created_at = datetime()
                        """, user_id=user_id, follow_id=follow_id)
                results.append({"neo4j": "success"})
                print("✅ Neo4j atualizado")
            except Exception as e:
                results.append({"neo4j": f"error: {e}"})
                print(f"❌ Neo4j falhou: {e}")
        
        # PROBLEMA: Se houve falhas parciais, os dados ficam inconsistentes!
        return results

    def close_connections(self):
        """Fechar todas as conexões"""
        if self.pg_conn:
            self.pg_conn.close()
        if self.mongo_client:
            self.mongo_client.close()
        if self.neo4j_driver:
            self.neo4j_driver.close()

# Cenário de teste épico
def test_quantum_chaos():
    print("🌌 INICIANDO TESTE DE CAOS QUÂNTICO")
    print("=" * 50)
    
    destroyer = QuantumDataDestroyer()
    
    # Teste 1: Sincronização básica
    print("\n🧪 TESTE 1: Sincronização básica")
    result = destroyer.sync_user_data(1)
    if result:
        print("📊 Resultado:", json.dumps(result, indent=2))
    
    # Teste 2: Atualização em cascata (vai causar inconsistência)
    print("\n🧪 TESTE 2: Atualização em cascata")
    changes = {
        "email": "novo@email.com",
        "preferences": {"theme": "dark", "notifications": True},
        "follows": [2, 3]
    }
    
    update_results = destroyer.update_across_dimensions(1, changes)
    print("📊 Resultados da atualização:", update_results)
    
    # Teste 3: Verificar inconsistência
    print("\n🧪 TESTE 3: Verificar estado após atualização")
    result_after = destroyer.sync_user_data(1)
    if result_after:
        print("📊 Estado atual:", json.dumps(result_after, indent=2))
    
    destroyer.close_connections()
    print("\n💀 REALIDADE QUÂNTICA AINDA FRAGMENTADA!")

if __name__ == "__main__":
    test_quantum_chaos()
