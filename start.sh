#!/bin/bash
# Script per avviare l'applicazione "Quelli del Sud"

echo "🚀 Avvio applicazione 'Quelli del Sud'"
echo "======================================"
echo ""

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Verifica Python
echo -n "Verifico Python... "
if command -v python3 &> /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo "Python 3 non trovato. Installalo prima di continuare."
    exit 1
fi

# Verifica dipendenze Python
echo -n "Verifico dipendenze Python... "
python3 -c "import flask, mysql.connector, bcrypt" 2>/dev/null
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo "Installando dipendenze..."
    pip3 install -r requirements.txt
fi

# Verifica MySQL
echo -n "Verifico connessione MySQL... "
python3 test_connection.py &> /dev/null
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓${NC}"
    echo ""
    echo -e "${GREEN}✅ Tutto pronto! Avvio l'applicazione...${NC}"
    echo ""
    echo "🌐 L'applicazione sarà disponibile su: http://localhost:5000"
    echo ""
    echo "👤 Utenti di test:"
    echo "   Admin: fabrizio.guzzetta@gmail.com / Lafamenera1"
    echo "   User:  bluedragon79@hotmail.it / Lafamenera"
    echo ""
    echo "Premi Ctrl+C per fermare l'applicazione"
    echo "======================================"
    echo ""

    # Avvia l'applicazione
    python3 app.py
else
    echo -e "${RED}✗${NC}"
    echo ""
    echo -e "${YELLOW}⚠️  MySQL non disponibile${NC}"
    echo ""
    echo "L'applicazione richiede MySQL per funzionare."
    echo ""
    echo "📋 Opzioni:"
    echo "  1. Setup manuale MySQL (vedi SETUP_INSTRUCTIONS.md)"
    echo "  2. Usa Docker: docker-compose up"
    echo ""
    echo "Per testare la connessione: python3 test_connection.py"
    exit 1
fi
