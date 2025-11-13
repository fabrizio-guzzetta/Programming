# 📋 Istruzioni di Setup Dettagliate

## ⚠️ Nota Importante
MySQL non è disponibile in questo ambiente. Per eseguire completamente l'applicazione, segui queste istruzioni sul tuo sistema locale.

## 🔧 Setup Completo (Sistema Locale)

### 1. Installa MySQL

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo systemctl enable mysql
```

**macOS (con Homebrew):**
```bash
brew install mysql
brew services start mysql
```

**Windows:**
- Scarica MySQL Community Server da: https://dev.mysql.com/downloads/mysql/
- Segui l'installazione guidata
- Avvia il servizio MySQL

### 2. Configura il Database

```bash
# Accedi a MySQL
mysql -u root -p

# Crea il database
CREATE DATABASE test_db;
USE test_db;

# Importa lo schema iniziale
source /percorso/alla/directory/Database_progetto.sql

# Importa le nuove tabelle
source /percorso/alla/directory/update_database.sql

# Verifica le tabelle create
SHOW TABLES;

# Esci
EXIT;
```

### 3. Aggiorna le Credenziali

Modifica il file `connection.py` con le tue credenziali:
```python
connect = connector.connect(
    host="localhost",
    user="root",
    password="TUA_PASSWORD_MYSQL",
    database="test_db"
)
```

### 4. Installa le Dipendenze Python

```bash
cd /percorso/alla/directory/Programming
pip install flask mysql-connector-python bcrypt werkzeug
```

### 5. Avvia l'Applicazione

```bash
python3 app.py
```

L'applicazione sarà disponibile su: http://localhost:5000

### 6. Accedi con gli Utenti di Test

**Amministratore:**
- Email: `fabrizio.guzzetta@gmail.com`
- Password: `Lafamenera1`

**Utente Standard:**
- Email: `bluedragon79@hotmail.it`
- Password: `Lafamenera`

## 🚀 Alternative Rapide

### Opzione 1: Docker (Raccomandato)

Creo un file `docker-compose.yml` per avviare tutto automaticamente:

```yaml
version: '3.8'

services:
  mysql:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: password
      MYSQL_DATABASE: test_db
    ports:
      - "3306:3306"
    volumes:
      - ./Database_progetto.sql:/docker-entrypoint-initdb.d/01-schema.sql
      - ./update_database.sql:/docker-entrypoint-initdb.d/02-update.sql

  webapp:
    build: .
    ports:
      - "5000:5000"
    depends_on:
      - mysql
    environment:
      DB_HOST: mysql
      DB_USER: root
      DB_PASSWORD: password
      DB_NAME: test_db
```

Avvia con:
```bash
docker-compose up
```

### Opzione 2: Usare un Database Online

Puoi usare servizi gratuiti come:
- **PlanetScale** (MySQL compatibile)
- **Railway** (MySQL)
- **AWS RDS Free Tier**
- **Google Cloud SQL**

Aggiorna semplicemente `connection.py` con le credenziali del servizio cloud.

## 🐛 Risoluzione Problemi

### Errore: "Can't connect to MySQL server"
- Verifica che MySQL sia in esecuzione: `sudo systemctl status mysql`
- Controlla che la porta 3306 sia aperta
- Verifica username e password in `connection.py`

### Errore: "Access denied for user"
- Verifica le credenziali in `connection.py`
- Assicurati che l'utente abbia i permessi sul database

### Errore: "Table doesn't exist"
- Esegui gli script SQL: `python3 setup_database.py`
- Oppure manualmente da MySQL

### L'app non si avvia
- Controlla che tutte le dipendenze siano installate
- Verifica che la porta 5000 non sia già in uso
- Controlla i log per errori specifici

## 📞 Supporto

Se incontri problemi:
1. Controlla i log dell'applicazione
2. Verifica che MySQL sia configurato correttamente
3. Assicurati che tutte le dipendenze siano installate
4. Consulta la documentazione di Flask e MySQL

## ✅ Checklist Pre-Avvio

- [ ] MySQL installato e in esecuzione
- [ ] Database `test_db` creato
- [ ] Script SQL eseguiti (schema iniziale + update)
- [ ] Credenziali aggiornate in `connection.py`
- [ ] Dipendenze Python installate
- [ ] Porta 5000 disponibile

Una volta completati tutti i passi, l'applicazione sarà completamente funzionante! 🎉
