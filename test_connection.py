#!/usr/bin/env python3
"""Script per testare la connessione al database"""

import sys

def test_mysql_connection():
    try:
        from mysql import connector

        print("✓ Modulo mysql-connector-python installato correttamente\n")

        print("Tentativo di connessione al database...")
        connect = connector.connect(
            host="localhost",
            user="root",
            password="password",
            database="test_db"
        )

        print("✅ Connessione al database riuscita!")

        cursor = connect.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        print(f"\n📊 Tabelle trovate nel database ({len(tables)}):")
        for table in tables:
            print(f"  - {table[0]}")

        cursor.close()
        connect.close()

        print("\n✅ Tutto configurato correttamente!")
        print("Puoi avviare l'applicazione con: python3 app.py")
        return True

    except ImportError:
        print("❌ Errore: mysql-connector-python non installato")
        print("Installa con: pip install mysql-connector-python")
        return False

    except Exception as e:
        print(f"❌ Errore di connessione: {e}\n")
        print("📋 ISTRUZIONI DI SETUP:")
        print("=" * 60)
        print("\n1. Installa e avvia MySQL:")
        print("   Ubuntu/Debian: sudo apt install mysql-server && sudo systemctl start mysql")
        print("   macOS: brew install mysql && brew services start mysql")
        print("   Windows: Scarica da https://dev.mysql.com/downloads/mysql/")

        print("\n2. Crea il database:")
        print("   mysql -u root -p")
        print("   CREATE DATABASE test_db;")
        print("   USE test_db;")
        print("   source Database_progetto.sql;")
        print("   source update_database.sql;")

        print("\n3. Verifica le credenziali in connection.py")

        print("\n4. Alternativa: Usa Docker")
        print("   docker-compose up")

        print("\n" + "=" * 60)
        print("\nPer istruzioni complete, consulta: SETUP_INSTRUCTIONS.md")
        return False

if __name__ == "__main__":
    success = test_mysql_connection()
    sys.exit(0 if success else 1)
