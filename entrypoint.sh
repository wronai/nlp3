#!/bin/bash
set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║       Data API Tester - Universal Validator        ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════╝${NC}"
echo ""

# Function to wait for service
wait_for_service() {
    local url=$1
    local name=$2
    local max_attempts=30
    local attempt=1
    
    echo -e "${YELLOW}Waiting for $name...${NC}"
    
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f "$url" > /dev/null 2>&1; then
            echo -e "${GREEN}✓ $name is ready${NC}"
            return 0
        fi
        sleep 1
        attempt=$((attempt + 1))
    done
    
    echo -e "${RED}✗ $name failed to start${NC}"
    return 1
}

# Parse arguments
case "$1" in
    run)
        shift
        
        # Wait for services if URLs are provided
        if [ -n "$REST_API_URL" ]; then
            wait_for_service "$REST_API_URL/health" "REST API"
        fi
        
        if [ -n "$GRAPHQL_API_URL" ]; then
            wait_for_service "$GRAPHQL_API_URL/" "GraphQL API"
        fi
        
        if [ -n "$JSON_SERVER_URL" ]; then
            wait_for_service "$JSON_SERVER_URL" "JSON Server"
        fi
        
        echo ""
        echo -e "${BLUE}Starting tests...${NC}"
        echo ""
        
        # Run the API tester
        python -m src.api_tester run "$@"
        ;;
    
    quick)
        shift
        python -m src.api_tester quick "$@"
        ;;
    
    validate)
        shift
        python -m src.api_tester validate "$@"
        ;;
    
    shell)
        exec /bin/bash
        ;;
    
    --help|-h|help)
        echo "Usage: entrypoint.sh [command] [options]"
        echo ""
        echo "Commands:"
        echo "  run         Run API tests from config file"
        echo "  quick       Quick test a single URL"
        echo "  validate    Validate a file against JSON Schema"
        echo "  shell       Open interactive shell"
        echo "  --help      Show this help"
        echo ""
        echo "Examples:"
        echo "  entrypoint.sh run --config config/test-config.yaml"
        echo "  entrypoint.sh run --tags smoke"
        echo "  entrypoint.sh quick https://api.example.com/health"
        echo "  entrypoint.sh validate data.json schema.json"
        ;;
    
    *)
        # Default: run tests
        if [ -z "$1" ]; then
            python -m src.api_tester run
        else
            python -m src.api_tester "$@"
        fi
        ;;
esac
