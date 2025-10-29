#!/usr/bin/env python3
"""
📈 Performance Monitor - AI Development Challenges
Monitora performance do sistema durante os desafios
"""

import psutil
import time
import json
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

class PerformanceMonitor:
    def __init__(self):
        self.start_time = datetime.now()
        self.data_points = []
        self.alerts = []
        
        # Thresholds para alertas
        self.thresholds = {
            "cpu_percent": 80,
            "memory_percent": 85,
            "disk_percent": 90,
            "network_mb_per_sec": 100,
            "docker_container_limit": 20
        }
    
    def get_system_stats(self):
        """Coleta estatísticas do sistema"""
        stats = {
            "timestamp": datetime.now().isoformat(),
            "cpu": {
                "percent": psutil.cpu_percent(interval=1),
                "cores": psutil.cpu_count(),
                "frequency": psutil.cpu_freq()._asdict() if psutil.cpu_freq() else None
            },
            "memory": {
                "total": psutil.virtual_memory().total,
                "available": psutil.virtual_memory().available,
                "percent": psutil.virtual_memory().percent,
                "used": psutil.virtual_memory().used
            },
            "disk": {
                "total": psutil.disk_usage('/').total,
                "used": psutil.disk_usage('/').used,
                "free": psutil.disk_usage('/').free,
                "percent": psutil.disk_usage('/').percent
            },
            "network": self.get_network_stats(),
            "processes": self.get_top_processes(),
            "docker": self.get_docker_stats()
        }
        
        return stats
    
    def get_network_stats(self):
        """Coleta estatísticas de rede"""
        net_io = psutil.net_io_counters()
        return {
            "bytes_sent": net_io.bytes_sent,
            "bytes_recv": net_io.bytes_recv,
            "packets_sent": net_io.packets_sent,
            "packets_recv": net_io.packets_recv
        }
    
    def get_top_processes(self, limit=10):
        """Pega os processos que mais consomem recursos"""
        processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                proc_info = proc.info
                if proc_info['cpu_percent'] > 0 or proc_info['memory_percent'] > 0:
                    processes.append(proc_info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # Ordena por CPU e pega os top
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
        return processes[:limit]
    
    def get_docker_stats(self):
        """Coleta estatísticas do Docker"""
        try:
            # Verifica se Docker está rodando
            result = subprocess.run(['docker', 'info'], 
                                  capture_output=True, text=True)
            if result.returncode != 0:
                return {"status": "not_running"}
            
            # Conta containers
            containers_result = subprocess.run(['docker', 'ps', '-q'], 
                                             capture_output=True, text=True)
            running_containers = len(containers_result.stdout.strip().split('\n')) if containers_result.stdout.strip() else 0
            
            # Estatísticas de containers
            stats_result = subprocess.run(['docker', 'stats', '--no-stream', '--format', 
                                         'table {{.Container}},{{.CPUPerc}},{{.MemUsage}},{{.NetIO}}'], 
                                        capture_output=True, text=True)
            
            container_stats = []
            if stats_result.returncode == 0 and running_containers > 0:
                lines = stats_result.stdout.strip().split('\n')[1:]  # Skip header
                for line in lines:
                    if line.strip():
                        parts = line.split(',')
                        if len(parts) >= 4:
                            container_stats.append({
                                "name": parts[0],
                                "cpu": parts[1],
                                "memory": parts[2],
                                "network": parts[3]
                            })
            
            return {
                "status": "running",
                "running_containers": running_containers,
                "container_stats": container_stats
            }
            
        except Exception as e:
            return {"status": "error", "error": str(e)}
    
    def check_alerts(self, stats):
        """Verifica se há alertas baseado nos thresholds"""
        alerts = []
        
        # CPU
        if stats["cpu"]["percent"] > self.thresholds["cpu_percent"]:
            alerts.append({
                "type": "cpu_high",
                "message": f"CPU alta: {stats['cpu']['percent']:.1f}%",
                "severity": "warning",
                "timestamp": stats["timestamp"]
            })
        
        # Memory
        if stats["memory"]["percent"] > self.thresholds["memory_percent"]:
            alerts.append({
                "type": "memory_high",
                "message": f"Memória alta: {stats['memory']['percent']:.1f}%",
                "severity": "warning",
                "timestamp": stats["timestamp"]
            })
        
        # Disk
        if stats["disk"]["percent"] > self.thresholds["disk_percent"]:
            alerts.append({
                "type": "disk_high",
                "message": f"Disco cheio: {stats['disk']['percent']:.1f}%",
                "severity": "critical",
                "timestamp": stats["timestamp"]
            })
        
        # Docker containers
        docker_stats = stats.get("docker", {})
        if docker_stats.get("running_containers", 0) > self.thresholds["docker_container_limit"]:
            alerts.append({
                "type": "too_many_containers",
                "message": f"Muitos containers: {docker_stats['running_containers']}",
                "severity": "warning",
                "timestamp": stats["timestamp"]
            })
        
        return alerts
    
    def format_bytes(self, bytes_value):
        """Formata bytes em unidades legíveis"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.1f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.1f} PB"
    
    def print_stats(self, stats):
        """Imprime estatísticas formatadas"""
        print(f"\n🖥️  SISTEMA - {datetime.now().strftime('%H:%M:%S')}")
        print("="*50)
        
        # CPU
        print(f"🔥 CPU: {stats['cpu']['percent']:.1f}% ({stats['cpu']['cores']} cores)")
        
        # Memory
        memory = stats['memory']
        print(f"💾 RAM: {memory['percent']:.1f}% ({self.format_bytes(memory['used'])}/{self.format_bytes(memory['total'])})")
        
        # Disk
        disk = stats['disk']
        print(f"💿 Disco: {disk['percent']:.1f}% ({self.format_bytes(disk['used'])}/{self.format_bytes(disk['total'])})")
        
        # Top processes
        print(f"\n🏃 TOP PROCESSOS:")
        for i, proc in enumerate(stats['processes'][:5], 1):
            print(f"  {i}. {proc['name'][:20]:20} CPU: {proc['cpu_percent']:5.1f}% MEM: {proc['memory_percent']:5.1f}%")
        
        # Docker
        docker = stats['docker']
        if docker['status'] == 'running':
            print(f"\n🐳 DOCKER: {docker['running_containers']} containers rodando")
            if docker['container_stats']:
                for container in docker['container_stats'][:3]:
                    print(f"  {container['name'][:15]:15} CPU: {container['cpu']:8} MEM: {container['memory']}")
        else:
            print(f"\n🐳 DOCKER: {docker['status']}")
    
    def start_monitoring(self, duration_minutes=60, interval_seconds=10):
        """Inicia monitoramento contínuo"""
        print(f"📊 Iniciando monitoramento por {duration_minutes} minutos...")
        print(f"⏱️  Intervalo: {interval_seconds} segundos")
        print("Pressione Ctrl+C para parar\n")
        
        end_time = datetime.now() + timedelta(minutes=duration_minutes)
        
        try:
            while datetime.now() < end_time:
                stats = self.get_system_stats()
                self.data_points.append(stats)
                
                # Verifica alertas
                new_alerts = self.check_alerts(stats)
                self.alerts.extend(new_alerts)
                
                # Imprime estatísticas
                self.print_stats(stats)
                
                # Imprime alertas novos
                for alert in new_alerts:
                    severity_emoji = "🚨" if alert["severity"] == "critical" else "⚠️"
                    print(f"{severity_emoji} ALERTA: {alert['message']}")
                
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n⏹️  Monitoramento interrompido pelo usuário")
        
        self.generate_report()
    
    def generate_report(self):
        """Gera relatório final"""
        if not self.data_points:
            print("❌ Nenhum dado coletado")
            return
        
        duration = datetime.now() - self.start_time
        
        # Estatísticas agregadas
        cpu_values = [dp['cpu']['percent'] for dp in self.data_points]
        memory_values = [dp['memory']['percent'] for dp in self.data_points]
        
        report = {
            "monitoring_duration": str(duration),
            "data_points_collected": len(self.data_points),
            "cpu_stats": {
                "average": sum(cpu_values) / len(cpu_values),
                "max": max(cpu_values),
                "min": min(cpu_values)
            },
            "memory_stats": {
                "average": sum(memory_values) / len(memory_values),
                "max": max(memory_values),
                "min": min(memory_values)
            },
            "alerts_total": len(self.alerts),
            "alerts_by_type": {},
            "timestamp": datetime.now().isoformat()
        }
        
        # Conta alertas por tipo
        for alert in self.alerts:
            alert_type = alert['type']
            if alert_type not in report['alerts_by_type']:
                report['alerts_by_type'][alert_type] = 0
            report['alerts_by_type'][alert_type] += 1
        
        print(f"\n📈 RELATÓRIO DE MONITORAMENTO")
        print("="*50)
        print(f"⏱️  Duração: {duration}")
        print(f"📊 Pontos coletados: {len(self.data_points)}")
        print(f"🔥 CPU - Média: {report['cpu_stats']['average']:.1f}% | Max: {report['cpu_stats']['max']:.1f}%")
        print(f"💾 RAM - Média: {report['memory_stats']['average']:.1f}% | Max: {report['memory_stats']['max']:.1f}%")
        print(f"🚨 Total de alertas: {len(self.alerts)}")
        
        if self.alerts:
            print(f"\n📋 ALERTAS POR TIPO:")
            for alert_type, count in report['alerts_by_type'].items():
                print(f"  {alert_type}: {count}")
        
        # Salva relatório
        filename = f"performance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump({
                "report": report,
                "raw_data": self.data_points,
                "alerts": self.alerts
            }, f, indent=2)
        
        print(f"💾 Relatório salvo em: {filename}")

def main():
    """Função principal"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Monitor de Performance - AI Development Challenges')
    parser.add_argument('--duration', type=int, default=60, help='Duração em minutos (padrão: 60)')
    parser.add_argument('--interval', type=int, default=10, help='Intervalo em segundos (padrão: 10)')
    parser.add_argument('--once', action='store_true', help='Executa apenas uma vez')
    
    args = parser.parse_args()
    
    monitor = PerformanceMonitor()
    
    if args.once:
        stats = monitor.get_system_stats()
        monitor.print_stats(stats)
        alerts = monitor.check_alerts(stats)
        for alert in alerts:
            severity_emoji = "🚨" if alert["severity"] == "critical" else "⚠️"
            print(f"{severity_emoji} ALERTA: {alert['message']}")
    else:
        monitor.start_monitoring(args.duration, args.interval)

if __name__ == "__main__":
    main()
