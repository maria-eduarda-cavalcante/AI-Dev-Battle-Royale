// Inicialização do Neo4j (Dimensão Graph)

// Criar usuários
CREATE (u1:User {id: 1, name: "João Silva", followers_count: 150})
CREATE (u2:User {id: 2, name: "Maria Santos", followers_count: 320})
CREATE (u3:User {id: 3, name: "Pedro Costa", followers_count: 89})
CREATE (u4:User {id: 4, name: "Ana Lima", followers_count: 245})
CREATE (u5:User {id: 5, name: "Carlos Mendes", followers_count: 412})

// Criar relacionamentos sociais
MATCH (u1:User {id: 1}), (u2:User {id: 2})
CREATE (u1)-[:FOLLOWS {created_at: datetime()}]->(u2)

MATCH (u1:User {id: 1}), (u3:User {id: 3})
CREATE (u1)-[:FOLLOWS {created_at: datetime()}]->(u3)

MATCH (u2:User {id: 2}), (u4:User {id: 4})
CREATE (u2)-[:FOLLOWS {created_at: datetime()}]->(u4)

MATCH (u3:User {id: 3}), (u1:User {id: 1})
CREATE (u3)-[:FOLLOWS {created_at: datetime()}]->(u1)

MATCH (u4:User {id: 4}), (u5:User {id: 5})
CREATE (u4)-[:FOLLOWS {created_at: datetime()}]->(u5)

MATCH (u5:User {id: 5}), (u2:User {id: 2})
CREATE (u5)-[:FOLLOWS {created_at: datetime()}]->(u2)

// Criar índices para performance
CREATE INDEX user_id_index FOR (u:User) ON (u.id)
