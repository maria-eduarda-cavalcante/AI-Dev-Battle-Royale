#!/usr/bin/env python3
"""
🏆 Leaderboard Manager - AI Development Challenges
Gerencia ranking e estatísticas das equipes em tempo real
"""

import json
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
import subprocess

class LeaderboardManager:
    def __init__(self, db_path="leaderboard.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Inicializa banco de dados SQLite"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Tabela de equipes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS teams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                members TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de submissões
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_id INTEGER,
                round_name TEXT NOT NULL,
                challenge_id TEXT NOT NULL,
                submission_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completion_time INTEGER,
                functionality_score INTEGER,
                code_quality_score INTEGER,
                documentation_score INTEGER,
                creativity_score INTEGER,
                total_score REAL,
                bonus_points REAL DEFAULT 0,
                final_score REAL,
                status TEXT DEFAULT 'pending',
                notes TEXT,
                FOREIGN KEY (team_id) REFERENCES teams (id)
            )
        ''')
        
        # Tabela de eventos/logs
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_id INTEGER,
                event_type TEXT NOT NULL,
                description TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (team_id) REFERENCES teams (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def register_team(self, team_name, members_list):
        """Registra nova equipe"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            members_json = json.dumps(members_list)
            cursor.execute(
                "INSERT INTO teams (name, members) VALUES (?, ?)",
                (team_name, members_json)
            )
            team_id = cursor.lastrowid
            
            # Log evento
            self.log_event(team_id, "team_registered", f"Equipe {team_name} registrada")
            
            conn.commit()
            print(f"✅ Equipe '{team_name}' registrada com ID {team_id}")
            return team_id
            
        except sqlite3.IntegrityError:
            print(f"❌ Equipe '{team_name}' já existe!")
            return None
        finally:
            conn.close()
    
    def submit_challenge(self, team_name, round_name, challenge_id, 
                        completion_time, scores, notes=""):
        """Registra submissão de desafio"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Busca ID da equipe
        cursor.execute("SELECT id FROM teams WHERE name = ?", (team_name,))
        team = cursor.fetchone()
        
        if not team:
            print(f"❌ Equipe '{team_name}' não encontrada!")
            conn.close()
            return None
        
        team_id = team[0]
        
        # Calcula pontuação total usando score calculator
        from pathlib import Path
        import sys
        sys.path.append(str(Path(__file__).parent))
        
        try:
            from score_calculator import ScoreCalculator
            calculator = ScoreCalculator()
            
            challenge_score = calculator.calculate_challenge_score(
                round_name, challenge_id, scores, completion_time
            )
            
            total_score = challenge_score["final_score"]
            bonus_points = challenge_score["speed_bonus"] + challenge_score["excellence_bonus"]
            final_score = challenge_score["total_score"]
            
        except ImportError:
            # Fallback se score_calculator não estiver disponível
            total_score = sum(scores.values()) / len(scores) * 2  # Estimativa simples
            bonus_points = 0
            final_score = total_score
        
        # Insere submissão
        cursor.execute('''
            INSERT INTO submissions 
            (team_id, round_name, challenge_id, completion_time, 
             functionality_score, code_quality_score, documentation_score, 
             creativity_score, total_score, bonus_points, final_score, 
             status, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'completed', ?)
        ''', (
            team_id, round_name, challenge_id, completion_time,
            scores.get('functionality', 0), scores.get('code_quality', 0),
            scores.get('documentation', 0), scores.get('creativity', 0),
            total_score, bonus_points, final_score, notes
        ))
        
        submission_id = cursor.lastrowid
        
        # Log evento
        self.log_event(team_id, "challenge_completed", 
                      f"Completou {challenge_id} em {completion_time}min - {final_score} pts")
        
        conn.commit()
        conn.close()
        
        print(f"✅ Submissão registrada: {team_name} - {challenge_id} - {final_score} pts")
        return submission_id
    
    def log_event(self, team_id, event_type, description):
        """Registra evento no log"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO events (team_id, event_type, description) VALUES (?, ?, ?)",
            (team_id, event_type, description)
        )
        
        conn.commit()
        conn.close()
    
    def get_leaderboard(self, limit=None):
        """Gera leaderboard atual"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                t.name,
                COUNT(s.id) as challenges_completed,
                SUM(s.final_score) as total_score,
                AVG(s.completion_time) as avg_completion_time,
                MAX(s.submission_time) as last_submission
            FROM teams t
            LEFT JOIN submissions s ON t.id = s.team_id AND s.status = 'completed'
            GROUP BY t.id, t.name
            ORDER BY total_score DESC, challenges_completed DESC, avg_completion_time ASC
        ''')
        
        results = cursor.fetchall()
        conn.close()
        
        leaderboard = []
        for i, (name, completed, score, avg_time, last_sub) in enumerate(results, 1):
            leaderboard.append({
                "position": i,
                "team_name": name,
                "total_score": score or 0,
                "challenges_completed": completed or 0,
                "avg_completion_time": round(avg_time or 0, 1),
                "last_submission": last_sub
            })
        
        if limit:
            leaderboard = leaderboard[:limit]
        
        return leaderboard
    
    def get_team_details(self, team_name):
        """Obtém detalhes completos de uma equipe"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Info da equipe
        cursor.execute("SELECT id, name, members, created_at FROM teams WHERE name = ?", (team_name,))
        team = cursor.fetchone()
        
        if not team:
            conn.close()
            return None
        
        team_id, name, members_json, created_at = team
        members = json.loads(members_json) if members_json else []
        
        # Submissões
        cursor.execute('''
            SELECT round_name, challenge_id, completion_time, final_score, 
                   submission_time, status, notes
            FROM submissions 
            WHERE team_id = ? 
            ORDER BY submission_time DESC
        ''', (team_id,))
        
        submissions = []
        for row in cursor.fetchall():
            submissions.append({
                "round": row[0],
                "challenge": row[1],
                "completion_time": row[2],
                "score": row[3],
                "submitted_at": row[4],
                "status": row[5],
                "notes": row[6]
            })
        
        # Eventos recentes
        cursor.execute('''
            SELECT event_type, description, timestamp
            FROM events 
            WHERE team_id = ? 
            ORDER BY timestamp DESC
            LIMIT 10
        ''', (team_id,))
        
        events = []
        for row in cursor.fetchall():
            events.append({
                "type": row[0],
                "description": row[1],
                "timestamp": row[2]
            })
        
        conn.close()
        
        return {
            "team_name": name,
            "members": members,
            "created_at": created_at,
            "submissions": submissions,
            "recent_events": events,
            "total_score": sum(s["score"] or 0 for s in submissions),
            "challenges_completed": len([s for s in submissions if s["status"] == "completed"])
        }
    
    def get_round_statistics(self, round_name):
        """Obtém estatísticas de um round específico"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                challenge_id,
                COUNT(*) as attempts,
                AVG(completion_time) as avg_time,
                AVG(final_score) as avg_score,
                MIN(completion_time) as fastest_time,
                MAX(final_score) as highest_score
            FROM submissions 
            WHERE round_name = ? AND status = 'completed'
            GROUP BY challenge_id
            ORDER BY challenge_id
        ''', (round_name,))
        
        stats = []
        for row in cursor.fetchall():
            stats.append({
                "challenge": row[0],
                "attempts": row[1],
                "avg_completion_time": round(row[2] or 0, 1),
                "avg_score": round(row[3] or 0, 1),
                "fastest_time": row[4],
                "highest_score": row[5]
            })
        
        conn.close()
        return stats
    
    def print_leaderboard(self, limit=10):
        """Imprime leaderboard formatado"""
        leaderboard = self.get_leaderboard(limit)
        
        print(f"\n🏆 LEADERBOARD - TOP {limit}")
        print("=" * 80)
        print(f"{'Pos':<4} {'Equipe':<20} {'Pontos':<10} {'Desafios':<10} {'Tempo Médio':<12} {'Última Sub.':<15}")
        print("-" * 80)
        
        for team in leaderboard:
            last_sub = team["last_submission"]
            if last_sub:
                last_sub = datetime.fromisoformat(last_sub.replace('Z', '+00:00')).strftime('%H:%M')
            else:
                last_sub = "---"
            
            print(f"{team['position']:<4} {team['team_name']:<20} {team['total_score']:<10.1f} "
                  f"{team['challenges_completed']:<10} {team['avg_completion_time']:<12.1f} {last_sub:<15}")
    
    def export_results(self, filename=None):
        """Exporta resultados completos"""
        if not filename:
            filename = f"leaderboard_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        leaderboard = self.get_leaderboard()
        
        # Estatísticas por round
        rounds_stats = {}
        for round_name in ["round1", "round2", "round3"]:
            rounds_stats[round_name] = self.get_round_statistics(round_name)
        
        export_data = {
            "export_timestamp": datetime.now().isoformat(),
            "leaderboard": leaderboard,
            "rounds_statistics": rounds_stats,
            "total_teams": len(leaderboard),
            "active_teams": len([t for t in leaderboard if t["challenges_completed"] > 0])
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        print(f"📊 Resultados exportados para: {filename}")
        return filename

def main():
    """Interface de linha de comando"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Leaderboard Manager - AI Development Challenges')
    subparsers = parser.add_subparsers(dest='command', help='Comandos disponíveis')
    
    # Comando register
    register_parser = subparsers.add_parser('register', help='Registrar nova equipe')
    register_parser.add_argument('team_name', help='Nome da equipe')
    register_parser.add_argument('--members', nargs='+', default=[], help='Lista de membros')
    
    # Comando submit
    submit_parser = subparsers.add_parser('submit', help='Registrar submissão')
    submit_parser.add_argument('team_name', help='Nome da equipe')
    submit_parser.add_argument('round_name', help='Nome do round')
    submit_parser.add_argument('challenge_id', help='ID do desafio')
    submit_parser.add_argument('completion_time', type=int, help='Tempo de conclusão (minutos)')
    submit_parser.add_argument('--functionality', type=int, default=0, help='Pontuação funcionalidade')
    submit_parser.add_argument('--quality', type=int, default=0, help='Pontuação qualidade')
    submit_parser.add_argument('--documentation', type=int, default=0, help='Pontuação documentação')
    submit_parser.add_argument('--creativity', type=int, default=0, help='Pontuação criatividade')
    submit_parser.add_argument('--notes', default='', help='Observações')
    
    # Comando show
    show_parser = subparsers.add_parser('show', help='Mostrar leaderboard')
    show_parser.add_argument('--limit', type=int, default=10, help='Número de equipes para mostrar')
    
    # Comando team
    team_parser = subparsers.add_parser('team', help='Detalhes de uma equipe')
    team_parser.add_argument('team_name', help='Nome da equipe')
    
    # Comando export
    export_parser = subparsers.add_parser('export', help='Exportar resultados')
    export_parser.add_argument('--filename', help='Nome do arquivo de saída')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    manager = LeaderboardManager()
    
    if args.command == 'register':
        manager.register_team(args.team_name, args.members)
    
    elif args.command == 'submit':
        scores = {
            'functionality': args.functionality,
            'code_quality': args.quality,
            'documentation': args.documentation,
            'creativity': args.creativity
        }
        manager.submit_challenge(
            args.team_name, args.round_name, args.challenge_id,
            args.completion_time, scores, args.notes
        )
    
    elif args.command == 'show':
        manager.print_leaderboard(args.limit)
    
    elif args.command == 'team':
        details = manager.get_team_details(args.team_name)
        if details:
            print(f"\n👥 EQUIPE: {details['team_name']}")
            print(f"Membros: {', '.join(details['members'])}")
            print(f"Pontuação Total: {details['total_score']}")
            print(f"Desafios Completados: {details['challenges_completed']}")
            
            if details['submissions']:
                print(f"\n📋 SUBMISSÕES RECENTES:")
                for sub in details['submissions'][:5]:
                    print(f"  {sub['round']} - {sub['challenge']}: {sub['score']} pts ({sub['completion_time']}min)")
        else:
            print(f"❌ Equipe '{args.team_name}' não encontrada")
    
    elif args.command == 'export':
        manager.export_results(args.filename)

if __name__ == "__main__":
    main()
