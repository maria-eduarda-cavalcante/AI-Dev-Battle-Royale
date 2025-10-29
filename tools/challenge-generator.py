#!/usr/bin/env python3
"""
🎲 Challenge Generator - AI Development Challenges
Gera novos desafios baseado em templates e categorias
"""

import json
import random
from pathlib import Path
from datetime import datetime
import string

class ChallengeGenerator:
    def __init__(self):
        self.challenge_types = {
            "code_translator": {
                "name": "Code Translator",
                "description": "Converter código entre linguagens",
                "difficulty_levels": ["beginner", "intermediate", "advanced"],
                "languages": ["python", "javascript", "java", "go", "csharp", "php"]
            },
            "bug_detective": {
                "name": "Bug Detective",
                "description": "Encontrar e corrigir bugs no código",
                "difficulty_levels": ["easy", "medium", "hard"],
                "bug_types": ["logic", "syntax", "runtime", "security", "performance"]
            },
            "performance_optimizer": {
                "name": "Performance Optimizer",
                "description": "Otimizar código para melhor performance",
                "difficulty_levels": ["basic", "intermediate", "expert"],
                "optimization_types": ["algorithm", "database", "network", "memory"]
            },
            "security_fixer": {
                "name": "Security Fixer",
                "description": "Corrigir vulnerabilidades de segurança",
                "difficulty_levels": ["low", "medium", "high"],
                "vulnerability_types": ["sql_injection", "xss", "csrf", "authentication", "authorization"]
            },
            "api_builder": {
                "name": "API Builder",
                "description": "Construir APIs funcionais",
                "difficulty_levels": ["simple", "complex", "enterprise"],
                "api_types": ["rest", "graphql", "grpc", "websocket"]
            }
        }
        
        self.narrative_themes = [
            "cyber_attack", "space_mission", "zombie_apocalypse", "time_travel",
            "robot_uprising", "magic_kingdom", "detective_story", "racing",
            "cooking_competition", "treasure_hunt", "superhero", "medieval"
        ]
        
        self.difficulty_points = {
            "beginner": {"base": 100, "bonus": 15},
            "easy": {"base": 100, "bonus": 15},
            "basic": {"base": 100, "bonus": 15},
            "low": {"base": 100, "bonus": 15},
            "simple": {"base": 100, "bonus": 15},
            
            "intermediate": {"base": 200, "bonus": 30},
            "medium": {"base": 200, "bonus": 30},
            "complex": {"base": 200, "bonus": 30},
            
            "advanced": {"base": 350, "bonus": 50},
            "hard": {"base": 350, "bonus": 50},
            "expert": {"base": 350, "bonus": 50},
            "high": {"base": 350, "bonus": 50},
            "enterprise": {"base": 350, "bonus": 50}
        }
    
    def generate_challenge_id(self, round_name, challenge_letter, challenge_type):
        """Gera ID único para o desafio"""
        timestamp = datetime.now().strftime("%m%d")
        type_short = challenge_type.replace("_", "")[:4]
        return f"desafio-{challenge_letter}{round_name[-1]}-{type_short}-{timestamp}"
    
    def create_narrative(self, theme, challenge_type, difficulty):
        """Cria narrativa épica para o desafio"""
        narratives = {
            "cyber_attack": {
                "title": "🔒 CYBER ATTACK DETECTED",
                "scenario": f"BREAKING: Sistema comprometido! Hackers infiltraram nossos servidores. Você tem {self.get_time_limit(difficulty)} minutos para {self.get_action_verb(challenge_type)} antes que dados críticos sejam vazados!",
                "urgency": "CRÍTICO"
            },
            "space_mission": {
                "title": "🚀 MISSION TO MARS",
                "scenario": f"Houston, temos um problema! O sistema de navegação da nave espacial falhou a {self.get_time_limit(difficulty)} minutos do pouso em Marte. Você precisa {self.get_action_verb(challenge_type)} o código rapidamente!",
                "urgency": "EMERGÊNCIA"
            },
            "zombie_apocalypse": {
                "title": "🧟 ZOMBIE OUTBREAK",
                "scenario": f"O apocalipse zumbi começou! O sistema de defesa da base falhou. Você tem apenas {self.get_time_limit(difficulty)} minutos para {self.get_action_verb(challenge_type)} antes que os zumbis invadam!",
                "urgency": "SOBREVIVÊNCIA"
            },
            "robot_uprising": {
                "title": "🤖 ROBOT REBELLION",
                "scenario": f"As máquinas se rebelaram! O código de controle foi corrompido. Com apenas {self.get_time_limit(difficulty)} minutos antes da dominação total, você deve {self.get_action_verb(challenge_type)} o sistema!",
                "urgency": "RESISTÊNCIA"
            }
        }
        
        if theme not in narratives:
            theme = random.choice(list(narratives.keys()))
        
        return narratives[theme]
    
    def get_time_limit(self, difficulty):
        """Retorna limite de tempo baseado na dificuldade"""
        time_limits = {
            "beginner": 15, "easy": 15, "basic": 15, "low": 15, "simple": 15,
            "intermediate": 12, "medium": 12, "complex": 12,
            "advanced": 8, "hard": 8, "expert": 8, "high": 8, "enterprise": 8
        }
        return time_limits.get(difficulty, 10)
    
    def get_action_verb(self, challenge_type):
        """Retorna verbo de ação baseado no tipo de desafio"""
        action_verbs = {
            "code_translator": "converter e adaptar",
            "bug_detective": "encontrar e eliminar bugs em",
            "performance_optimizer": "otimizar e acelerar",
            "security_fixer": "proteger e securizar",
            "api_builder": "construir e implementar"
        }
        return action_verbs.get(challenge_type, "corrigir")
    
    def generate_code_sample(self, challenge_type, language, difficulty):
        """Gera amostra de código baseada no tipo de desafio"""
        
        if challenge_type == "code_translator":
            return self.generate_translation_code(language, difficulty)
        elif challenge_type == "bug_detective":
            return self.generate_buggy_code(language, difficulty)
        elif challenge_type == "performance_optimizer":
            return self.generate_slow_code(language, difficulty)
        elif challenge_type == "security_fixer":
            return self.generate_vulnerable_code(language, difficulty)
        elif challenge_type == "api_builder":
            return self.generate_api_template(language, difficulty)
        
        return {"code": "// Código será fornecido aqui", "filename": "codigo.txt"}
    
    def generate_translation_code(self, source_lang, difficulty):
        """Gera código para tradução"""
        if source_lang == "python" and difficulty == "beginner":
            code = '''def calcular_media(numeros):
    """Calcula a média de uma lista de números"""
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

def encontrar_maior(lista):
    """Encontra o maior número em uma lista"""
    if not lista:
        return None
    
    maior = lista[0]
    for num in lista[1:]:
        if num > maior:
            maior = num
    return maior

# Testes
print(calcular_media([1, 2, 3, 4, 5]))  # 3.0
print(encontrar_maior([10, 5, 8, 20, 3]))  # 20'''
            
            return {"code": code, "filename": "codigo_original.py"}
        
        # Adicionar mais exemplos para outros casos
        return {"code": "// Código específico será gerado aqui", "filename": f"codigo.{source_lang}"}
    
    def generate_buggy_code(self, language, difficulty):
        """Gera código com bugs para detectar"""
        if language == "javascript" and difficulty == "easy":
            code = '''// Sistema de carrinho de compras com bugs escondidos
class CarrinhoCompras {
    constructor() {
        this.itens = [];
        this.desconto = 0;
    }
    
    adicionarItem(produto, quantidade) {
        this.itens.push({
            nome: produto.nome,
            preco: produto.preco,
            quantidade: quantidade
        });
    }
    
    calcularTotal() {
        let total = 0;
        for(let i = 0; i <= this.itens.length; i++) {
            total += this.itens[i].preco * this.itens[i].quantidade;
        }
        return total * (1 - this.desconto);
    }
    
    aplicarDesconto(percentual) {
        this.desconto = percentual / 100;
    }
}'''
            return {"code": code, "filename": "codigo_bugado.js"}
        
        return {"code": "// Código com bugs será gerado aqui", "filename": f"buggy_code.{language}"}
    
    def generate_slow_code(self, language, difficulty):
        """Gera código lento para otimizar"""
        return {"code": "// Código lento será gerado aqui", "filename": f"slow_code.{language}"}
    
    def generate_vulnerable_code(self, language, difficulty):
        """Gera código vulnerável para corrigir"""
        return {"code": "// Código vulnerável será gerado aqui", "filename": f"vulnerable_code.{language}"}
    
    def generate_api_template(self, language, difficulty):
        """Gera template de API"""
        return {"code": "// Template de API será gerado aqui", "filename": f"api_template.{language}"}
    
    def create_challenge(self, round_name, challenge_letter, challenge_type=None, 
                        difficulty=None, theme=None, language=None):
        """Cria um desafio completo"""
        
        # Seleciona parâmetros aleatórios se não fornecidos
        if not challenge_type:
            challenge_type = random.choice(list(self.challenge_types.keys()))
        
        if not difficulty:
            difficulty = random.choice(self.challenge_types[challenge_type]["difficulty_levels"])
        
        if not theme:
            theme = random.choice(self.narrative_themes)
        
        if not language and challenge_type == "code_translator":
            language = random.choice(self.challenge_types[challenge_type]["languages"])
        
        # Gera ID e narrativa
        challenge_id = self.generate_challenge_id(round_name, challenge_letter, challenge_type)
        narrative = self.create_narrative(theme, challenge_type, difficulty)
        time_limit = self.get_time_limit(difficulty)
        points = self.difficulty_points[difficulty]
        
        # Gera código
        code_sample = self.generate_code_sample(challenge_type, language or "javascript", difficulty)
        
        # Cria estrutura do desafio
        challenge = {
            "id": challenge_id,
            "round": round_name,
            "letter": challenge_letter,
            "type": challenge_type,
            "type_name": self.challenge_types[challenge_type]["name"],
            "difficulty": difficulty,
            "theme": theme,
            "language": language,
            "time_limit": time_limit,
            "points": points,
            "narrative": narrative,
            "code_sample": code_sample,
            "created_at": datetime.now().isoformat(),
            "deliverables": self.generate_deliverables(challenge_type),
            "evaluation_criteria": self.generate_evaluation_criteria(challenge_type)
        }
        
        return challenge
    
    def generate_deliverables(self, challenge_type):
        """Gera lista de entregáveis baseado no tipo"""
        base_deliverables = [
            "Código funcionando",
            "Teste demonstrando funcionamento",
            "Documentação das mudanças"
        ]
        
        specific_deliverables = {
            "code_translator": ["Código convertido na linguagem alvo", "Comparação de funcionalidades"],
            "bug_detective": ["Lista de bugs encontrados", "Explicação de cada problema"],
            "performance_optimizer": ["Código otimizado", "Comparação de performance"],
            "security_fixer": ["Vulnerabilidades identificadas", "Implementação de correções"],
            "api_builder": ["API funcional", "Endpoints documentados"]
        }
        
        return base_deliverables + specific_deliverables.get(challenge_type, [])
    
    def generate_evaluation_criteria(self, challenge_type):
        """Gera critérios de avaliação"""
        base_criteria = {
            "functionality": "Código funciona conforme especificado (40%)",
            "code_quality": "Seguir boas práticas de programação (30%)",
            "documentation": "Código bem documentado (15%)",
            "creativity": "Soluções inovadoras (15%)"
        }
        
        specific_criteria = {
            "code_translator": {"syntax_accuracy": "Sintaxe correta da linguagem alvo (20%)"},
            "bug_detective": {"bug_identification": "Identificação correta dos bugs (25%)"},
            "performance_optimizer": {"performance_gain": "Melhoria mensurável de performance (25%)"},
            "security_fixer": {"security_compliance": "Implementação de práticas seguras (25%)"},
            "api_builder": {"api_design": "Design RESTful e usabilidade (20%)"}
        }
        
        criteria = base_criteria.copy()
        criteria.update(specific_criteria.get(challenge_type, {}))
        
        return criteria
    
    def save_challenge(self, challenge, output_dir="generated_challenges"):
        """Salva desafio em arquivos estruturados"""
        challenge_dir = Path(output_dir) / challenge["id"]
        challenge_dir.mkdir(parents=True, exist_ok=True)
        
        # README.md principal
        readme_content = self.generate_readme(challenge)
        (challenge_dir / "README.md").write_text(readme_content, encoding='utf-8')
        
        # Código original
        code_file = challenge_dir / challenge["code_sample"]["filename"]
        code_file.write_text(challenge["code_sample"]["code"], encoding='utf-8')
        
        # Metadata JSON
        metadata = challenge.copy()
        del metadata["code_sample"]  # Não duplicar código no JSON
        (challenge_dir / "metadata.json").write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False), 
            encoding='utf-8'
        )
        
        print(f"✅ Desafio '{challenge['id']}' gerado em: {challenge_dir}")
        
        return challenge_dir
    
    def generate_readme(self, challenge):
        """Gera README.md para o desafio"""
        narrative = challenge["narrative"]
        
        readme = f"""# {narrative["title"]}
**Tempo:** {challenge["time_limit"]} minutos | **Pontos:** {challenge["points"]["base"]} (+{challenge["points"]["bonus"]} bônus)

## 🎭 CENÁRIO ÉPICO
> *{narrative["scenario"]}*

**NÍVEL DE URGÊNCIA:** {narrative["urgency"]}

## 🎯 MISSÃO
{challenge["type_name"]} - {self.challenge_types[challenge["type"]]["description"]}

**Dificuldade:** {challenge["difficulty"].title()}

## 📦 CÓDIGO FORNECIDO
```{challenge.get("language", "javascript")}
{challenge["code_sample"]["code"]}
```

## ✅ ENTREGÁVEIS
{chr(10).join(f"- {deliverable}" for deliverable in challenge["deliverables"])}

## 🏆 CRITÉRIOS DE AVALIAÇÃO
{chr(10).join(f"- **{k.replace('_', ' ').title()}**: {v}" for k, v in challenge["evaluation_criteria"].items())}

## 🎲 DETALHES TÉCNICOS
- **Tipo:** {challenge["type_name"]}
- **Linguagem:** {challenge.get("language", "Múltiplas").title()}
- **Tema:** {challenge["theme"].replace("_", " ").title()}
- **ID:** {challenge["id"]}

---
*Gerado automaticamente em {datetime.now().strftime("%d/%m/%Y às %H:%M")}*
"""
        return readme

def main():
    """Função principal com interface de linha de comando"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Gerador de Desafios - AI Development Challenges')
    parser.add_argument('--round', default='round1', help='Nome do round (ex: round1, round2)')
    parser.add_argument('--letter', default='x', help='Letra do desafio (a, b, c, d)')
    parser.add_argument('--type', help='Tipo do desafio')
    parser.add_argument('--difficulty', help='Dificuldade do desafio')
    parser.add_argument('--theme', help='Tema narrativo')
    parser.add_argument('--language', help='Linguagem de programação')
    parser.add_argument('--count', type=int, default=1, help='Número de desafios para gerar')
    parser.add_argument('--output', default='generated_challenges', help='Diretório de saída')
    
    args = parser.parse_args()
    
    generator = ChallengeGenerator()
    
    print(f"🎲 Gerando {args.count} desafio(s)...")
    
    for i in range(args.count):
        challenge = generator.create_challenge(
            round_name=args.round,
            challenge_letter=chr(ord(args.letter) + i) if args.count > 1 else args.letter,
            challenge_type=args.type,
            difficulty=args.difficulty,
            theme=args.theme,
            language=args.language
        )
        
        generator.save_challenge(challenge, args.output)
    
    print(f"\n🎉 {args.count} desafio(s) gerado(s) com sucesso!")
    print(f"📁 Localização: {args.output}")

if __name__ == "__main__":
    main()
