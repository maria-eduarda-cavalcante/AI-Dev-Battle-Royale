<?php
// TEMPLATE PARA SOLUÇÃO MODERNA
// Complete as implementações marcadas com TODO

// TODO: Implementar configuração segura
class Config {
    const DB_HOST = 'localhost';
    const DB_NAME = 'sistema_login';
    const DB_USER = 'root';
    const DB_PASS = '';
    
    // TODO: Gerar secret key segura
    const SECRET_KEY = 'SUA_CHAVE_SECRETA_AQUI';
}

class Database {
    private $pdo;
    
    public function __construct() {
        // TODO: Implementar conexão PDO segura
        try {
            $this->pdo = new PDO(
                "mysql:host=" . Config::DB_HOST . ";dbname=" . Config::DB_NAME,
                Config::DB_USER,
                Config::DB_PASS,
                [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
            );
        } catch (PDOException $e) {
            die("Erro de conexão: " . $e->getMessage());
        }
    }
    
    public function getUserByEmail($email) {
        // TODO: Implementar query com prepared statement
        $stmt = $this->pdo->prepare("SELECT * FROM usuarios WHERE email = ?");
        $stmt->execute([$email]);
        return $stmt->fetch(PDO::FETCH_ASSOC);
    }
}

class Auth {
    private $db;
    
    public function __construct() {
        $this->db = new Database();
    }
    
    public function login($email, $password) {
        // TODO: Implementar login seguro
        $user = $this->db->getUserByEmail($email);
        
        if ($user && password_verify($password, $user['senha'])) {
            $_SESSION['user_id'] = $user['id'];
            $_SESSION['user_name'] = $user['nome'];
            return true;
        }
        
        return false;
    }
    
    public function generateCSRFToken() {
        // TODO: Implementar geração de token CSRF
        if (!isset($_SESSION['csrf_token'])) {
            $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
        }
        return $_SESSION['csrf_token'];
    }
    
    public function validateCSRFToken($token) {
        // TODO: Implementar validação de token CSRF
        return isset($_SESSION['csrf_token']) && hash_equals($_SESSION['csrf_token'], $token);
    }
}

// TODO: Implementar a lógica principal do sistema
session_start();

$auth = new Auth();
$error = '';
$success = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // TODO: Validar CSRF token
    
    if (isset($_POST['email']) && isset($_POST['password'])) {
        $email = filter_var($_POST['email'], FILTER_SANITIZE_EMAIL);
        $password = $_POST['password'];
        
        if ($auth->login($email, $password)) {
            $success = "Login realizado com sucesso!";
            // TODO: Sanitizar nome do usuário para exibição
            $welcome_name = htmlspecialchars($_SESSION['user_name'], ENT_QUOTES, 'UTF-8');
        } else {
            $error = "Email ou senha inválidos";
        }
    }
}

$csrf_token = $auth->generateCSRFToken();
?>

<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sistema Moderno - Login</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 400px; margin: 50px auto; padding: 20px; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; }
        input { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; }
        button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        .error { color: red; margin: 10px 0; }
        .success { color: green; margin: 10px 0; }
    </style>
</head>
<body>
    <h2>Sistema Moderno - Login</h2>
    
    <?php if ($error): ?>
        <div class="error"><?php echo htmlspecialchars($error, ENT_QUOTES, 'UTF-8'); ?></div>
    <?php endif; ?>
    
    <?php if ($success): ?>
        <div class="success"><?php echo $success; ?></div>
        <p>Bem-vindo, <?php echo $welcome_name ?? ''; ?>!</p>
    <?php endif; ?>
    
    <form method="POST">
        <!-- TODO: Adicionar campo CSRF token -->
        <input type="hidden" name="csrf_token" value="<?php echo $csrf_token; ?>">
        
        <div class="form-group">
            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>
        </div>
        
        <div class="form-group">
            <label for="password">Senha:</label>
            <input type="password" id="password" name="password" required>
        </div>
        
        <button type="submit">Login</button>
    </form>
</body>
</html>
