from flask import Flask, request, render_template_string, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "123456"  # VULNERABILIDADE 1: Secret key fraco

# Setup básico do banco
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            email TEXT,
            is_admin INTEGER DEFAULT 0
        )
    ''')
    # Usuário de teste
    conn.execute("INSERT OR IGNORE INTO users (username, password, email, is_admin) VALUES (?, ?, ?, ?)",
                ("admin", "admin123", "admin@test.com", 1))
    conn.execute("INSERT OR IGNORE INTO users (username, password, email, is_admin) VALUES (?, ?, ?, ?)",
                ("user", "user123", "user@test.com", 0))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return '''
    <h1>Sistema Vulnerável</h1>
    <p><a href="/login">Login</a></p>
    <p><a href="/upload">Upload de Arquivos</a></p>
    <p><a href="/admin">Área Administrativa</a></p>
    <p><a href="/search">Pesquisar</a></p>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return '''
        <form method="POST">
            <h2>Login</h2>
            <input type="text" name="username" placeholder="Username" required><br><br>
            <input type="password" name="password" placeholder="Password" required><br><br>
            <input type="submit" value="Login">
        </form>
        '''
    
    username = request.form['username']
    password = request.form['password']
    
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    conn = sqlite3.connect('database.db')
    cursor = conn.execute(query)
    user = cursor.fetchone()
    conn.close()
    
    if user:
        session['user_id'] = user[0]
        session['username'] = user[1]
        session['is_admin'] = user[4]
        return render_template_string(f"<h1>Bem-vindo {username}!</h1><p><a href='/'>Voltar</a></p>")
    else:
        return "Login inválido"

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'GET':
        return '''
        <form method="POST" enctype="multipart/form-data">
            <h2>Upload de Arquivo</h2>
            <input type="file" name="file" required><br><br>
            <input type="submit" value="Upload">
        </form>
        '''
    
    file = request.files['file']
    if file:
        # Criar diretório se não existir
        os.makedirs('uploads', exist_ok=True)
        file.save(f"uploads/{file.filename}")
        return f"Upload realizado: {file.filename}"
    return "Nenhum arquivo enviado"

@app.route('/admin/<action>')
def admin(action):
    if action == "delete_all":
        os.system("rm -rf uploads/*")  
        return "Todos os arquivos foram deletados"
    elif action == "list":
        try:
            files = os.listdir('uploads')
            return f"Arquivos: {', '.join(files)}"
        except:
            return "Diretório não encontrado"
    elif action == "users":
        conn = sqlite3.connect('database.db')
        users = conn.execute("SELECT username, email FROM users").fetchall()
        conn.close()
        return f"Usuários: {users}"
    
    return f"Ação {action} executada"

@app.route('/search')
def search():
    term = request.args.get('q', '')
    return f"<h1>Resultados para: {term}</h1><p>Nenhum resultado encontrado.</p>"

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect('/login')
    
    conn = sqlite3.connect('database.db')
    user = conn.execute("SELECT * FROM users WHERE id=?", (session['user_id'],)).fetchone()
    conn.close()
    
    if user:
        return f'''
        <h2>Perfil do Usuário</h2>
        <p>Username: {user[1]}</p>
        <p>Email: {user[3]}</p>
        <p>Admin: {'Sim' if user[4] else 'Não'}</p>
        <p><a href="/">Voltar</a></p>
        '''
    return "Usuário não encontrado"

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
