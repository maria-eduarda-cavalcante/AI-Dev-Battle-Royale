import re
import random

def validar_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def gerar_senha_forte(tamanho=12):
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

def calcular_hash_simples(texto):
    hash_value = 0
    for char in texto:
        hash_value = (hash_value * 31 + ord(char)) % 1000000
    return hash_value

# Testes básicos
if __name__ == "__main__":
    print("=== TESTES PYTHON ORIGINAL ===")
    print(f"Validar email: {validar_email('test@example.com')}")  # True
    print(f"Senha forte: {gerar_senha_forte(8)}")              # Senha aleatória de 8 chars
    print(f"Hash simples: {calcular_hash_simples('hello')}")    # Valor hash numérico
