#!/usr/bin/env python3
"""
🔍 Environment Checker - AI Development Challenges
Verifica se todas as dependências necessárias estão instaladas
"""

import subprocess
import sys
import json
from pathlib import Path

class EnvironmentChecker:
    def __init__(self):
        self.checks = []
        self.errors = []
        self.warnings = []
    
    def run_command(self, command):
        """Executa comando e retorna resultado"""
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=10
            )
            return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
        except subprocess.TimeoutExpired:
            return False, "", "Timeout"
        except Exception as e:
            return False, "", str(e)
    
    def check_command_exists(self, command, name, min_version=None):
        """Verifica se comando existe e versão mínima"""
        success, output, error = self.run_command(f"which {command}")
        
        if not success:
            self.errors.append(f"❌ {name} não encontrado")
            return False
        
        if min_version:
            version_success, version_output, _ = self.run_command(f"{command} --version")
            if version_success:
                self.checks.append(f"✅ {name} encontrado: {version_output.split()[0] if version_output else 'versão desconhecida'}")
            else:
                self.warnings.append(f"⚠️  {name} encontrado mas versão não detectada")
        else:
            self.checks.append(f"✅ {name} encontrado")
        
        return True
    
    def check_docker_running(self):
        """Verifica se Docker está rodando"""
        success, output, error = self.run_command("docker ps")
        
        if success:
            self.checks.append("✅ Docker está rodando")
            return True
        else:
            self.errors.append("❌ Docker não está rodando ou não está instalado")
            return False
    
    def check_node_modules(self):
        """Verifica se node_modules existem nos projetos"""
        node_projects = [
            "round1/desafio-d1-challenge-surprise",
            "round2/desafio-b2-performance-apocalypse",
            "round2/desafio-d2-microservices-chaos/order-service",
            "round2/desafio-d2-microservices-chaos/product-service", 
            "round2/desafio-d2-microservices-chaos/user-service",
            "round3/desafio-a3-deployment-dragon",
            "round3/desafio-b3-ai-integration-kraken"
        ]
        
        missing_deps = []
        for project in node_projects:
            if not Path(project, "node_modules").exists():
                missing_deps.append(project)
        
        if missing_deps:
            self.warnings.append(f"⚠️  Dependências Node.js faltando em: {', '.join(missing_deps)}")
        else:
            self.checks.append("✅ Todas as dependências Node.js instaladas")
    
    def check_python_packages(self):
        """Verifica pacotes Python essenciais"""
        packages = ["flask", "fastapi", "requests", "docker", "pymongo", "psycopg2", "neo4j"]
        missing = []
        
        for package in packages:
            success, _, _ = self.run_command(f"python3 -c 'import {package}'")
            if not success:
                missing.append(package)
        
        if missing:
            self.warnings.append(f"⚠️  Pacotes Python faltando: {', '.join(missing)}")
        else:
            self.checks.append("✅ Pacotes Python essenciais instalados")
    
    def check_ports(self):
        """Verifica se portas essenciais estão livres"""
        ports = [3000, 3001, 3002, 5000, 8000, 8080, 5432, 27017, 7474]
        busy_ports = []
        
        for port in ports:
            success, _, _ = self.run_command(f"lsof -i :{port}")
            if success:
                busy_ports.append(str(port))
        
        if busy_ports:
            self.warnings.append(f"⚠️  Portas ocupadas: {', '.join(busy_ports)}")
        else:
            self.checks.append("✅ Portas essenciais disponíveis")
    
    def run_all_checks(self):
        """Executa todas as verificações"""
        print("🔍 Verificando Ambiente - AI Development Challenges\n")
        
        # Comandos essenciais
        self.check_command_exists("node", "Node.js", "18")
        self.check_command_exists("npm", "NPM")
        self.check_command_exists("python3", "Python 3", "3.8")
        self.check_command_exists("pip3", "pip3")
        self.check_command_exists("git", "Git")
        
        # Docker
        self.check_command_exists("docker", "Docker")
        self.check_command_exists("docker-compose", "Docker Compose")
        self.check_docker_running()
        
        # Dependências
        self.check_node_modules()
        self.check_python_packages()
        
        # Recursos do sistema
        self.check_ports()
        
        # Relatório final
        self.print_report()
    
    def print_report(self):
        """Imprime relatório final"""
        print("\n" + "="*60)
        print("📊 RELATÓRIO DE VERIFICAÇÃO")
        print("="*60)
        
        if self.checks:
            print("\n✅ VERIFICAÇÕES APROVADAS:")
            for check in self.checks:
                print(f"  {check}")
        
        if self.warnings:
            print("\n⚠️  AVISOS:")
            for warning in self.warnings:
                print(f"  {warning}")
        
        if self.errors:
            print("\n❌ PROBLEMAS CRÍTICOS:")
            for error in self.errors:
                print(f"  {error}")
            print("\n🚨 Corrija os problemas críticos antes de continuar!")
        
        # Status final
        print("\n" + "="*60)
        if not self.errors:
            if not self.warnings:
                print("🎉 AMBIENTE PERFEITO! Pronto para os desafios!")
            else:
                print("✅ AMBIENTE OK! Alguns avisos, mas pode prosseguir.")
        else:
            print("❌ AMBIENTE COM PROBLEMAS! Corrija antes de continuar.")
        print("="*60)

if __name__ == "__main__":
    checker = EnvironmentChecker()
    checker.run_all_checks()
