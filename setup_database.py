#!/usr/bin/env python3
"""Script per configurare il database con le nuove tabelle"""

from mysql import connector

# Connessione al database
try:
    connect = connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="test_db"
    )

    cursor = connect.cursor()

    # Leggi e esegui lo script SQL
    with open('update_database.sql', 'r', encoding='utf-8') as f:
        sql_script = f.read()

    # Esegui ogni statement SQL
    for statement in sql_script.split(';'):
        statement = statement.strip()
        if statement and not statement.startswith('--'):
            try:
                cursor.execute(statement)
                print(f"✓ Eseguito: {statement[:50]}...")
            except Exception as e:
                if 'already exists' in str(e).lower():
                    print(f"⚠ Tabella già esistente, skip")
                else:
                    print(f"✗ Errore: {e}")

    connect.commit()
    cursor.close()
    connect.close()

    print("\n✅ Database aggiornato con successo!")

except Exception as e:
    print(f"❌ Errore nella connessione al database: {e}")
    print("\nNota: Verifica che MySQL sia in esecuzione e che le credenziali siano corrette.")
