# Quelli del Sud - Piattaforma E-Learning

Piattaforma completa di e-learning per la gestione di corsi di programmazione, studenti e professori.

## Funzionalità Principali

### Per gli Studenti
- **Registrazione e Login**: Sistema di autenticazione completo
- **Gestione Corsi**: Iscrizione ai corsi, visualizzazione corsi attivi e completati
- **Area Storage**: Upload e download di file personali
- **Sistema di Progressi**: Tracciamento del progresso nei corsi con valutazioni
- **Appunti**: Sistema per prendere e gestire appunti personali
- **Job Applications**: Tracciamento delle candidature di lavoro
- **Pagamenti**: Gestione dei pagamenti dei corsi
- **Profilo**: Visualizzazione e modifica del proprio profilo

### Per gli Amministratori/Professori
- **Gestione Studenti**: Visualizzazione e gestione di tutti gli studenti
- **Gestione Corsi**: Creazione, modifica ed eliminazione di corsi
- **Valutazioni**: Sistema per assegnare valutazioni agli studenti
- **Download Lavori**: Scaricamento dei lavori degli studenti
- **Upload Materiale**: Caricamento di materiale didattico

## Installazione

### Prerequisiti
- Python 3.8+
- MySQL 8.0+
- pip (Python package manager)

### Setup Database

1. Importa il dump del database:
```bash
mysql -u root -p test_db < Database_progetto.sql
```

2. Esegui lo script per aggiungere le nuove tabelle:
```bash
mysql -u root -p test_db < update_database.sql
```

3. Aggiorna le credenziali del database in `connection.py`:
```python
connect = connector.connect(
    host="localhost",
    user="root",
    password="TUA_PASSWORD",
    database="test_db"
)
```

### Installazione Dipendenze

```bash
pip install flask mysql-connector-python bcrypt
```

### Avvio dell'Applicazione

```bash
python app.py
```

L'applicazione sarà disponibile su `http://localhost:5000`

## Struttura del Progetto

```
Programming/
├── app.py                      # File principale dell'applicazione
├── connection.py               # Configurazione connessione database
├── Database_progetto.sql       # Dump database iniziale
├── update_database.sql         # Script per nuove tabelle
├── uploads/                    # Directory per file caricati
├── templates/                  # Template HTML
│   ├── base.html              # Template base
│   ├── index.html             # Homepage
│   ├── chi_siamo.html         # Chi siamo
│   ├── contatti.html          # Contatti
│   ├── pagina_corsi.html      # Lista corsi
│   └── auth/                  # Template autenticati
│       ├── dashboard.html     # Dashboard studente
│       ├── dashboard_admin.html # Dashboard admin
│       ├── corsi_utente.html  # Corsi attivi
│       ├── corsi_superati.html # Corsi completati
│       ├── storage.html       # Area storage
│       ├── upload.html        # Upload file
│       ├── profilo.html       # Profilo utente
│       ├── appunti.html       # Appunti
│       ├── job_applications.html # Job applications
│       ├── progressi.html     # Progressi
│       ├── pagamenti.html     # Pagamenti
│       ├── gestione_studenti.html # Gestione studenti (admin)
│       ├── creacorso.html     # Crea corso
│       ├── eliminacorso.html  # Elimina corso
│       └── register.html      # Registrazione
└── static/                    # File statici
    └── assets/                # Risorse
        └── media/             # Immagini e loghi
```

## Utenti di Test

### Amministratore
- Email: `fabrizio.guzzetta@gmail.com`
- Password: `Lafamenera1`

### Utente Standard
- Email: `bluedragon79@hotmail.it`
- Password: `Lafamenera`

## Tecnologie Utilizzate

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Template Engine**: Jinja2
- **Autenticazione**: Flask Sessions

## Funzionalità Implementate

### Sistema di Autenticazione
- Login/Logout
- Registrazione utenti
- Gestione sessioni
- Protezione route con decorator `@login_required`

### Gestione Corsi
- Visualizzazione corsi per categoria (FED, BED, OTHER)
- Iscrizione ai corsi con limiti (max 20 studenti, max 1 professore)
- Sistema di valutazioni
- Tracciamento progressi

### Upload/Download File
- Supporto per vari formati (PDF, immagini, documenti, codice)
- Limite di 16MB per file
- Organizzazione per utente
- Sicurezza con `secure_filename`

### Sistema di Pagamenti
- Registrazione pagamenti
- Visualizzazione storico
- Supporto per diversi metodi di pagamento

### Comunicazione
- Newsletter via email
- Sistema di messaggi/contatti
- Salvataggio messaggi in JSON

## Note di Sicurezza

⚠️ **IMPORTANTE**: Questa è una versione di sviluppo. Prima di andare in produzione:

1. Cambia la `secret_key` in `app.py`
2. Implementa l'hashing delle password con bcrypt (già importato)
3. Usa HTTPS
4. Implementa CSRF protection
5. Valida tutti gli input
6. Implementa rate limiting
7. Usa variabili d'ambiente per le credenziali

## Sviluppi Futuri

- [ ] Sistema di chat in tempo reale
- [ ] Video lezioni integrate
- [ ] Quiz e test automatici
- [ ] Certificati PDF generati automaticamente
- [ ] Sistema di notifiche
- [ ] API REST per app mobile
- [ ] Dashboard con grafici e statistiche
- [ ] Sistema di recensioni corsi

## Supporto

Per problemi o domande, contatta l'amministratore o apri un issue.

## Licenza

Copyright © 2025 Quelli del Sud. Tutti i diritti riservati.
