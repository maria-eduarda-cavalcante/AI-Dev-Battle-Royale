// Inicialização do MongoDB (Dimensão Document)
db = db.getSiblingDB('quantum_db');

// Coleção de preferências de usuário
db.user_preferences.insertMany([
    {
        user_id: 1,
        preferences: {
            theme: "light",
            language: "pt-BR",
            notifications: true,
            privacy_level: "medium"
        },
        settings: {
            auto_sync: true,
            backup_enabled: false
        },
        created_at: new Date(),
        updated_at: new Date()
    },
    {
        user_id: 2,
        preferences: {
            theme: "dark",
            language: "en-US",
            notifications: false,
            privacy_level: "high"
        },
        settings: {
            auto_sync: false,
            backup_enabled: true
        },
        created_at: new Date(),
        updated_at: new Date()
    },
    {
        user_id: 3,
        preferences: {
            theme: "auto",
            language: "pt-BR",
            notifications: true,
            privacy_level: "low"
        },
        settings: {
            auto_sync: true,
            backup_enabled: true
        },
        created_at: new Date(),
        updated_at: new Date()
    }
]);

// Criar índices para performance
db.user_preferences.createIndex({ "user_id": 1 }, { unique: true });
db.user_preferences.createIndex({ "updated_at": 1 });

print("MongoDB (Dimensão Document) inicializado com sucesso!");
