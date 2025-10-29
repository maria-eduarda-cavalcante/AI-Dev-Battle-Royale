#!/bin/bash
"""
🏥 Docker Health Check - AI Development Challenges
Monitora saúde dos containers e serviços
"""

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Função para imprimir com cor
print_status() {
    local status=$1
    local message=$2
    case $status in
        "success")
            echo -e "${GREEN}✅ $message${NC}"
            ;;
        "warning")
            echo -e "${YELLOW}⚠️  $message${NC}"
            ;;
        "error")
            echo -e "${RED}❌ $message${NC}"
            ;;
        "info")
            echo -e "${BLUE}ℹ️  $message${NC}"
            ;;
    esac
}

# Função para verificar se Docker está rodando
check_docker_running() {
    print_status "info" "Verificando se Docker está rodando..."
    
    if ! docker info >/dev/null 2>&1; then
        print_status "error" "Docker não está rodando!"
        return 1
    fi
    
    print_status "success" "Docker está rodando"
    return 0
}

# Função para verificar containers específicos
check_containers() {
    print_status "info" "Verificando status dos containers..."
    
    # Lista de containers esperados para os desafios
    local expected_containers=(
        "postgres"
        "mongodb"
        "neo4j"
        "redis"
        "order-service"
        "product-service"
        "user-service"
    )
    
    local running_containers=$(docker ps --format "table {{.Names}}" | tail -n +2)
    
    echo -e "\n📊 CONTAINERS RODANDO:"
    if [ -z "$running_containers" ]; then
        print_status "warning" "Nenhum container rodando"
    else
        echo "$running_containers" | while read -r container; do
            if [ -n "$container" ]; then
                print_status "success" "$container"
            fi
        done
    fi
    
    echo -e "\n🔍 VERIFICAÇÃO DE CONTAINERS ESPERADOS:"
    for container in "${expected_containers[@]}"; do
        if docker ps --format "{{.Names}}" | grep -q "^${container}$"; then
            print_status "success" "$container está rodando"
        else
            print_status "warning" "$container não encontrado"
        fi
    done
}

# Função para verificar saúde dos containers
check_container_health() {
    print_status "info" "Verificando saúde dos containers..."
    
    local unhealthy_containers=$(docker ps --filter "health=unhealthy" --format "{{.Names}}")
    
    if [ -z "$unhealthy_containers" ]; then
        print_status "success" "Todos os containers estão saudáveis"
    else
        print_status "error" "Containers com problemas de saúde:"
        echo "$unhealthy_containers" | while read -r container; do
            print_status "error" "  $container"
        done
    fi
}

# Função para verificar uso de recursos
check_resource_usage() {
    print_status "info" "Verificando uso de recursos..."
    
    echo -e "\n💾 USO DE RECURSOS:"
    docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}" | head -10
}

# Função para verificar portas
check_ports() {
    print_status "info" "Verificando portas dos serviços..."
    
    local ports=(
        "3000:Node.js App"
        "3001:Order Service"
        "3002:Product Service"
        "3003:User Service"
        "5000:Flask App"
        "8000:FastAPI"
        "5432:PostgreSQL"
        "27017:MongoDB"
        "7474:Neo4j HTTP"
        "7687:Neo4j Bolt"
        "6379:Redis"
    )
    
    echo -e "\n🔌 STATUS DAS PORTAS:"
    for port_info in "${ports[@]}"; do
        local port=$(echo $port_info | cut -d: -f1)
        local service=$(echo $port_info | cut -d: -f2)
        
        if lsof -i :$port >/dev/null 2>&1; then
            print_status "success" "Porta $port ($service) em uso"
        else
            print_status "warning" "Porta $port ($service) livre"
        fi
    done
}

# Função para verificar logs de erro
check_container_logs() {
    print_status "info" "Verificando logs de erro recentes..."
    
    local containers=$(docker ps --format "{{.Names}}")
    
    if [ -z "$containers" ]; then
        print_status "warning" "Nenhum container para verificar logs"
        return
    fi
    
    echo -e "\n📝 LOGS DE ERRO (últimas 10 linhas):"
    echo "$containers" | while read -r container; do
        local error_logs=$(docker logs --tail 10 "$container" 2>&1 | grep -i "error\|exception\|fail" | head -3)
        
        if [ -n "$error_logs" ]; then
            print_status "warning" "Erros em $container:"
            echo "$error_logs" | sed 's/^/    /'
        fi
    done
}

# Função para verificar conectividade de rede
check_network_connectivity() {
    print_status "info" "Verificando conectividade de rede..."
    
    local networks=$(docker network ls --filter "name=ai-dev" --format "{{.Name}}")
    
    if [ -z "$networks" ]; then
        print_status "warning" "Nenhuma rede específica do projeto encontrada"
    else
        echo "$networks" | while read -r network; do
            print_status "success" "Rede $network ativa"
        done
    fi
}

# Função para cleanup de containers parados
cleanup_stopped_containers() {
    print_status "info" "Limpando containers parados..."
    
    local stopped_containers=$(docker ps -a --filter "status=exited" --format "{{.Names}}")
    
    if [ -z "$stopped_containers" ]; then
        print_status "success" "Nenhum container parado para limpar"
    else
        print_status "info" "Removendo containers parados..."
        docker container prune -f >/dev/null 2>&1
        print_status "success" "Containers parados removidos"
    fi
}

# Função para mostrar resumo do sistema
show_system_summary() {
    echo -e "\n" "="*60
    print_status "info" "RESUMO DO SISTEMA DOCKER"
    echo "="*60
    
    local total_containers=$(docker ps -a --format "{{.Names}}" | wc -l)
    local running_containers=$(docker ps --format "{{.Names}}" | wc -l)
    local images_count=$(docker images --format "{{.Repository}}" | wc -l)
    local networks_count=$(docker network ls --format "{{.Name}}" | wc -l)
    
    echo "📊 Estatísticas:"
    echo "  Containers total: $total_containers"
    echo "  Containers rodando: $running_containers"
    echo "  Imagens: $images_count"
    echo "  Redes: $networks_count"
}

# Função principal
main() {
    echo "🏥 Docker Health Check - AI Development Challenges"
    echo "================================================="
    
    # Verifica se Docker está rodando
    if ! check_docker_running; then
        exit 1
    fi
    
    # Executa todas as verificações
    check_containers
    check_container_health
    check_ports
    check_resource_usage
    check_container_logs
    check_network_connectivity
    
    # Opção de limpeza
    if [ "$1" = "--cleanup" ]; then
        cleanup_stopped_containers
    fi
    
    # Resumo final
    show_system_summary
    
    echo -e "\n✅ Verificação de saúde concluída!"
    echo "💡 Use --cleanup para remover containers parados"
}

# Executa função principal
main "$@"
