#!/usr/bin/env python3
"""
📊 Score Calculator - AI Development Challenges
Calcula pontuação baseado nos critérios de avaliação
"""

import json
import sys
from datetime import datetime
from pathlib import Path

class ScoreCalculator:
    def __init__(self):
        self.scoring_rules = {
            "round1": {
                "desafio-a1": {"base": 150, "bonus": 20, "time_limit": 10},
                "desafio-b1": {"base": 150, "bonus": 30, "time_limit": 10},
                "desafio-c1": {"base": 130, "bonus": 15, "time_limit": 10},
                "desafio-d1": {"base": 140, "bonus": 15, "time_limit": 10}
            },
            "round2": {
                "desafio-a2": {"base": 250, "bonus": 50, "time_limit": 12},
                "desafio-b2": {"base": 280, "bonus": 40, "time_limit": 12},
                "desafio-c2": {"base": 260, "bonus": 60, "time_limit": 12},
                "desafio-d2": {"base": 320, "bonus": 80, "time_limit": 12}
            },
            "round3": {
                "desafio-a3": {"base": 450, "bonus": 100, "time_limit": 10},
                "desafio-b3": {"base": 420, "bonus": 80, "time_limit": 10},
                "desafio-c3": {"base": 480, "bonus": 120, "time_limit": 10},
                "desafio-d3": {"base": 600, "bonus": 150, "time_limit": 10}
            }
        }
        
        self.criteria = {
            "functionality": {"weight": 0.40, "max": 100},
            "code_quality": {"weight": 0.30, "max": 100},
            "documentation": {"weight": 0.15, "max": 100},
            "creativity": {"weight": 0.15, "max": 100}
        }
    
    def calculate_challenge_score(self, round_name, challenge_id, scores, time_taken=None):
        """Calcula pontuação de um desafio específico"""
        if round_name not in self.scoring_rules:
            raise ValueError(f"Round inválido: {round_name}")
        
        if challenge_id not in self.scoring_rules[round_name]:
            raise ValueError(f"Desafio inválido: {challenge_id}")
        
        rules = self.scoring_rules[round_name][challenge_id]
        base_points = rules["base"]
        bonus_points = rules["bonus"]
        time_limit = rules["time_limit"]
        
        # Calcula pontuação base baseada nos critérios
        total_score = 0
        criterion_scores = {}
        
        for criterion, config in self.criteria.items():
            if criterion in scores:
                criterion_score = min(scores[criterion], config["max"])
                weighted_score = criterion_score * config["weight"]
                total_score += weighted_score
                criterion_scores[criterion] = {
                    "raw": criterion_score,
                    "weighted": weighted_score,
                    "weight": config["weight"]
                }
        
        # Aplica pontuação base
        final_score = (total_score / 100) * base_points
        
        # Calcula bônus por velocidade
        speed_bonus = 0
        if time_taken and time_taken <= time_limit:
            speed_multiplier = max(0, (time_limit - time_taken) / time_limit)
            speed_bonus = bonus_points * speed_multiplier
        
        # Bônus por excelência (score > 90)
        excellence_bonus = 0
        if total_score >= 90:
            excellence_bonus = bonus_points * 0.5
        
        total_final = final_score + speed_bonus + excellence_bonus
        
        return {
            "challenge": f"{round_name}-{challenge_id}",
            "base_points": base_points,
            "criterion_scores": criterion_scores,
            "raw_score": total_score,
            "final_score": round(final_score, 2),
            "speed_bonus": round(speed_bonus, 2),
            "excellence_bonus": round(excellence_bonus, 2),
            "total_score": round(total_final, 2),
            "time_taken": time_taken,
            "time_limit": time_limit
        }
    
    def calculate_team_score(self, team_results):
        """Calcula pontuação total de uma equipe"""
        total_score = 0
        round_scores = {}
        challenge_details = []
        
        for result in team_results:
            round_name = result["round"]
            challenge_id = result["challenge"]
            scores = result["scores"]
            time_taken = result.get("time_taken")
            
            challenge_score = self.calculate_challenge_score(
                round_name, challenge_id, scores, time_taken
            )
            
            total_score += challenge_score["total_score"]
            challenge_details.append(challenge_score)
            
            if round_name not in round_scores:
                round_scores[round_name] = 0
            round_scores[round_name] += challenge_score["total_score"]
        
        return {
            "team_total": round(total_score, 2),
            "round_scores": {k: round(v, 2) for k, v in round_scores.items()},
            "challenge_details": challenge_details,
            "challenges_completed": len(challenge_details)
        }
    
    def generate_leaderboard(self, teams_data):
        """Gera leaderboard com ranking"""
        leaderboard = []
        
        for team_name, team_results in teams_data.items():
            team_score = self.calculate_team_score(team_results)
            team_score["team_name"] = team_name
            leaderboard.append(team_score)
        
        # Ordena por pontuação total
        leaderboard.sort(key=lambda x: x["team_total"], reverse=True)
        
        # Adiciona posição
        for i, team in enumerate(leaderboard, 1):
            team["position"] = i
        
        return leaderboard
    
    def print_detailed_report(self, team_name, team_results):
        """Imprime relatório detalhado de uma equipe"""
        team_score = self.calculate_team_score(team_results)
        
        print(f"\n{'='*60}")
        print(f"📊 RELATÓRIO DETALHADO - EQUIPE: {team_name}")
        print(f"{'='*60}")
        
        print(f"\n🏆 PONTUAÇÃO TOTAL: {team_score['team_total']} pontos")
        print(f"🎯 DESAFIOS COMPLETADOS: {team_score['challenges_completed']}")
        
        print(f"\n📈 PONTUAÇÃO POR ROUND:")
        for round_name, score in team_score['round_scores'].items():
            print(f"  {round_name.upper()}: {score} pontos")
        
        print(f"\n📋 DETALHES POR DESAFIO:")
        for detail in team_score['challenge_details']:
            print(f"\n  🎯 {detail['challenge'].upper()}")
            print(f"    Base: {detail['final_score']} pts")
            if detail['speed_bonus'] > 0:
                print(f"    Bônus Velocidade: +{detail['speed_bonus']} pts")
            if detail['excellence_bonus'] > 0:
                print(f"    Bônus Excelência: +{detail['excellence_bonus']} pts")
            print(f"    TOTAL: {detail['total_score']} pts")
            
            if detail['time_taken']:
                print(f"    Tempo: {detail['time_taken']}/{detail['time_limit']} min")
            
            print(f"    Critérios:")
            for criterion, scores in detail['criterion_scores'].items():
                print(f"      {criterion.replace('_', ' ').title()}: {scores['raw']}/100 (peso: {scores['weight']*100}%)")
    
    def export_results(self, teams_data, filename="results.json"):
        """Exporta resultados para arquivo JSON"""
        leaderboard = self.generate_leaderboard(teams_data)
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "leaderboard": leaderboard,
            "total_teams": len(teams_data),
            "scoring_rules": self.scoring_rules
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Resultados exportados para: {filename}")

def main():
    """Exemplo de uso"""
    calculator = ScoreCalculator()
    
    # Exemplo de dados de equipes
    example_data = {
        "Equipe Alpha": [
            {
                "round": "round1",
                "challenge": "desafio-a1",
                "scores": {"functionality": 95, "code_quality": 90, "documentation": 85, "creativity": 80},
                "time_taken": 8
            },
            {
                "round": "round1", 
                "challenge": "desafio-b1",
                "scores": {"functionality": 88, "code_quality": 85, "documentation": 90, "creativity": 85},
                "time_taken": 9
            }
        ],
        "Equipe Beta": [
            {
                "round": "round1",
                "challenge": "desafio-a1", 
                "scores": {"functionality": 85, "code_quality": 80, "documentation": 75, "creativity": 90},
                "time_taken": 12
            }
        ]
    }
    
    # Gera leaderboard
    leaderboard = calculator.generate_leaderboard(example_data)
    
    print("🏆 LEADERBOARD:")
    for team in leaderboard:
        print(f"  {team['position']}. {team['team_name']}: {team['team_total']} pontos")
    
    # Relatório detalhado
    calculator.print_detailed_report("Equipe Alpha", example_data["Equipe Alpha"])

if __name__ == "__main__":
    main()
