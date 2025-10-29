def processar_dados(dados, filtros=None, ordenar_por=None, limite=None):
    """
    [ADICIONE SUA DOCSTRING AQUI]
    
    Args:
        dados: [DESCREVA O PARÂMETRO]
        filtros: [DESCREVA O PARÂMETRO]
        ordenar_por: [DESCREVA O PARÂMETRO]  
        limite: [DESCREVA O PARÂMETRO]
    
    Returns:
        [DESCREVA O RETORNO]
        
    Examples:
        [ADICIONE EXEMPLOS PRÁTICOS AQUI]
        
    Raises:
        [SE HOUVER EXCEÇÕES POSSÍVEIS]
    """
    if not dados:
        return []
    
    resultado = dados[:]
    
    if filtros:
        for campo, valor in filtros.items():
            if isinstance(valor, list):
                resultado = [item for item in resultado 
                           if item.get(campo) in valor]
            else:
                resultado = [item for item in resultado 
                           if item.get(campo) == valor]
    
    if ordenar_por:
        reverse = ordenar_por.startswith('-')
        campo = ordenar_por.lstrip('-')
        resultado.sort(key=lambda x: x.get(campo, ''), reverse=reverse)
    
    if limite and limite > 0:
        resultado = resultado[:limite]
    
    return resultado


# ADICIONE EXEMPLOS DE USO AQUI
if __name__ == "__main__":
    # Dados de exemplo
    dados_exemplo = [
        {"nome": "João", "idade": 30, "cidade": "SP"},
        {"nome": "Maria", "idade": 25, "cidade": "RJ"},
        {"nome": "Pedro", "idade": 35, "cidade": "SP"},
    ]
    
    # Exemplo 1: [DESCREVA O TESTE]
    print("Exemplo 1:")
    # resultado = processar_dados(...)
    
    # Exemplo 2: [DESCREVA O TESTE]
    print("Exemplo 2:")
    # resultado = processar_dados(...)
    
    # Adicione mais exemplos...
