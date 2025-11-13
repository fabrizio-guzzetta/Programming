from flask import Flask, render_template, redirect, session, request, flash, url_for
from connection import connect
from datetime import datetime
import json
import bcrypt
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "Il gatto mi ha mangiato la lingua"

# Configurazione upload
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx', 'zip', 'py', 'js', 'html', 'css'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Crea la cartella uploads se non esiste
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Devi effettuare il login per accedere a questa pagina', 'warning')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@app.context_processor
def layout_data():
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses_db")
    courses = cursor.fetchall()
    cursor.close()
    categories = set(map(lambda c: c['categoria'], courses)) 
    return {
        "courses": courses,
        "categories": categories
    }
    

@app.route("/iscriviti/<int:corso_id>", methods=["POST"])
def iscriviti_corso(corso_id):
    utente_id = session['user_id']  
    ruolo = request.form.get('ruolo', 'UTENTE')  
    
    cursor = connect.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT COUNT(*) as num_studenti 
        FROM iscrizioni_db 
        WHERE corso_id = %s AND ruolo = 'STUDENTE'
    """, [corso_id])
    
    num_studenti = cursor.fetchone()['num_studenti']
    
    if ruolo == 'STUDENTE' and num_studenti >= 20:
        flash("Corso pieno! Massimo 20 studenti.")
        cursor.close()
        return redirect(url_for('corsi'))
    
    if ruolo == 'ADMIN':
        cursor.execute("""
            SELECT COUNT(*) as num_admin 
            FROM iscrizioni_db 
            WHERE corso_id = %s AND ruolo = 'ADMIN'
        """, [corso_id])
        
        if cursor.fetchone()['num_admin'] >= 1:
            flash("Questo corso ha già un professore!")
            cursor.close()
            return redirect(url_for('corsi'))
    
    try:
        cursor.execute("""
            INSERT INTO iscrizioni_db (utente_id, corso_id, ruolo) 
            VALUES (%s, %s, %s)
        """, [utente_id, corso_id, ruolo])
        connect.commit()
        flash("Iscrizione completata!")
    except:
        flash("Errore: sei già iscritto a questo corso!")
    finally:
        cursor.close()
    
    return redirect(url_for('dashboard'))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chi_siamo")
def chi_siamo():
   return render_template("chi_siamo.html")


@app.route("/register", methods=["POST", "GET"])
def register():
    if request.method == "POST":
        for element in request.form:
            if not request.form[element]:
                return render_template("auth/register.html", message=f"Il campo {element} è richiesto")
        cursor = connect.cursor()
        cursor.execute("""INSERT INTO users_db(nome, cognome, email, password)VALUES(%s, %s, %s, %s)""", [request.form['username'], request.form['cognome'], request.form['email'], request.form['password']])
        connect.commit()

        cursor.close()

        session['username'] = request.form['username']
        session['cognome'] = request.form['cognome']
        session['email'] = request.form['email']
        session['password'] = request.form['password']

        return redirect(f"/login/{session['username']}")
    return render_template('auth/register.html')


@app.route("/login/<username>", methods=["POST", "GET"])
def dashboard(username):
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses_db")
    courses = cursor.fetchall()
    cursor.close()
    return render_template("auth/dashboard.html", message=f"Benvenuto{username}: complimenti,registrazione avvenuta con successo", username=username, cognome=session['cognome'], email=session['email'], password=session['password'], courses=courses)


@app.route("/createcourse", methods=["POST", "GET"])
def create():
    if request.method == "POST":
        cursor = connect.cursor(dictionary=True)
        
        # Verifica se il corso esiste già nel database
        cursor.execute("SELECT * FROM courses_db WHERE corso = %s", [request.form['corso']])
        corso_esistente = cursor.fetchone()
        
        if corso_esistente:
            # Il corso esiste già
            cursor.close()
            return render_template("auth/creacorso.html", message="Corso già esistente")
        else:
            # Il corso non esiste, inseriscilo
            cursor.execute("""
                INSERT INTO courses_db(corso, categoria, descrizione, durata_giorni, prezzo)
                VALUES(%s, %s, %s, %s, %s)
            """, [
                request.form['corso'], 
                request.form['categoria'], 
                request.form['descrizione'], 
                request.form['durata_giorni'], 
                request.form['prezzo']
            ])
            connect.commit()
            cursor.close()
            return render_template("corsi_utente.html", message="Corso creato con successo")
            
    # GET request - mostra il form vuoto
    return render_template("auth/creacorso.html")


@app.route("/deletecourse", methods=["POST", "GET"])
def delete():
    
    if request.method == "POST":
        curs_id = request.form.get('id')

        if not curs_id:
            flash("ID corso non fornito")
            return redirect(url_for("eliminacorso"))

        cursor = connect.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM courses_db WHERE id = %s", [curs_id])
        course = cursor.fetchone()
        
        if not course:
            cursor.close()
            flash("Corso da eliminare non trovato")
            return redirect(url_for("eliminacorso"))
        
        cursor.execute("DELETE FROM courses_db WHERE id = %s", [curs_id])
        connect.commit()
        cursor.close()
        flash("Corso eliminato con successo")
        return render_template("corsi_utente.html")
    
    return render_template("auth/eliminacorso.html")

@app.route("/login/admin/<username>", methods=["POST", "GET"])
def dashboard_admin(username):
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users_db WHERE nome = %s", [username])
    users = cursor.fetchall()
    cursor.execute("SELECT * FROM courses_db")
    courses = cursor.fetchall()
    cursor.close()
    
    if len(users) > 0:
        return render_template("auth/dashboard_admin.html", 
                             username_admin=username, 
                             username=username,
                             cognome=users[0]['cognome'], 
                             email=users[0]['email'], 
                             password=users[0]['pwd'],
                             courses=courses)
    else:
        return redirect("/")


@app.route("/login", methods=["POST", "GET"])
def login():
    for element in request.form:
        if not request.form[element]:
            flash(f"Il campo {element} è richiesto","error")
            return render_template('index.html')

    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users_db WHERE email = %s", [request.form['email']])
    users = cursor.fetchall()
    cursor.close()

    if len(users) == 0:
        flash("Credenziali Errate", "danger")
        return render_template("index.html")

    # Verifica password
    if request.form['password'] != users[0]['pwd']:
        flash("Credenziali Errate", "danger")
        return render_template("index.html")

    # Imposta session
    session['user_id'] = users[0]['id']
    session['username'] = users[0]['nome']
    session['cognome'] = users[0]['cognome']
    session['email'] = users[0]['email']
    session['ruolo'] = users[0]['ruolo']

    if users[0]['ruolo'].upper() != "UTENTE":
        return redirect(f"/login/admin/{users[0]['nome']}")
    else:
        return redirect(f"/login/{users[0]['nome']}")

@app.route("/corsi")
def corsi():
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses_db")
    courses = cursor.fetchall()
    cursor.close()
    return render_template("pagina_corsi.html", courses=courses)


@app.route("/contatti", methods=["GET", "POST"])
def contatti():
    if request.method == "GET":
        return render_template("contatti.html")
    
    nome = (request.form.get("nome") or "").strip()
    cognome = (request.form.get("cognome") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    motivo = (request.form.get("motivo") or "").strip()
    messaggio = (request.form.get("messaggio") or "").strip()
    
    if not nome or not cognome:
        flash("Nome e cognome sono obbligatori", "danger")
        return redirect(url_for("contatti"))
    
    if not is_valid_email(email):
        flash("Email non valida", "danger")
        return redirect(url_for("contatti"))
    
    if not motivo:
        flash("Seleziona un motivo del contatto", "danger")
        return redirect(url_for("contatti"))
    
    if not messaggio:
        flash("Il messaggio non può essere vuoto", "danger")
        return redirect(url_for("contatti"))
    
    nuovo_messaggio = {
        "nome": nome,
        "cognome": cognome,
        "email": email,
        "motivo": motivo,
        "messaggio": messaggio,
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        try:
            with open('messaggi.json', 'r', encoding='utf-8') as file:
                messaggi = json.load(file)
        except FileNotFoundError:
            messaggi = []
        
        messaggi.append(nuovo_messaggio)
        
        with open('messaggi.json', 'w', encoding='utf-8') as file:
            json.dump(messaggi, file, ensure_ascii=False, indent=4)
        
        flash("Messaggio inviato con successo!", "success")
        return redirect(url_for("index"))
        
    except Exception as e:
        flash(f"Errore nel salvataggio: {str(e)}", "danger")
        return redirect(url_for("contatti"))


@app.route("/logout")
def logout():
    session.clear()
    flash("Logout effettuato con successo", "success")
    return redirect(url_for('index'))

@app.route("/corsi_utente")
@login_required
def corsi_utente():
    user_id = session.get('user_id')
    username = session.get('username')

    cursor = connect.cursor(dictionary=True)

    # Query per ottenere i corsi a cui l'utente è iscritto
    cursor.execute("""
        SELECT c.*, i.ruolo, i.data_iscrizione, i.completato
        FROM courses_db c
        INNER JOIN iscrizioni_db i ON c.id = i.corso_id
        WHERE i.utente_id = %s AND i.completato = 0
        ORDER BY i.data_iscrizione DESC
    """, [user_id])

    corsi_attivi = cursor.fetchall()
    cursor.close()

    return render_template("auth/corsi_utente.html",
                          courses=corsi_attivi,
                          username=username)

@app.route("/corsi_superati")
@login_required
def corsi_superati():
    user_id = session.get('user_id')
    username = session.get('username')

    cursor = connect.cursor(dictionary=True)

    # Query per ottenere i corsi completati
    cursor.execute("""
        SELECT c.*, i.ruolo, i.data_iscrizione
        FROM courses_db c
        INNER JOIN iscrizioni_db i ON c.id = i.corso_id
        WHERE i.utente_id = %s AND i.completato = 1
        ORDER BY i.data_iscrizione DESC
    """, [user_id])

    corsi_completati = cursor.fetchall()
    cursor.close()

    return render_template("auth/corsi_superati.html",
                          courses=corsi_completati,
                          username=username)


def is_valid_email(addr: str) -> bool:
    if not addr:
        return False
    email = addr.strip().lower()
    if " " in email:
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@", 1)
    if not local or not domain:
        return False
    if local[0] == "." or local[-1] == "." or domain[0] == "." or domain[-1] == ".":
        return False
    if ".." in local or ".." in domain:
        return False
    if "." not in domain:
        return False
    for label in domain.split("."):
        if not label or label[0] == "-" or label[-1] == "-":
            return False
    return True


@app.route("/admin/newsletter", methods=["POST"])
def newsletter():  
    email = (request.form.get("email") or "").strip().lower()
    
    if not is_valid_email(email):
        flash("Email non valida.", "danger")
        return redirect(url_for("index"))
    
    cursor = connect.cursor(dictionary=True)
    
    
    cursor.execute("SELECT * FROM iscritti WHERE email = %s", [email])
    email_esistente = cursor.fetchone()
    
    if email_esistente:
        cursor.close()
        flash("L'email inserita è già presente", "warning")
        return redirect(url_for("index"))
    
  
    cursor.execute("INSERT INTO iscritti(email) VALUES(%s)", [email])
    connect.commit()
    cursor.close()
    
    flash("Iscrizione completata con successo!", "success")
    return redirect(url_for("index"))


@app.route("/upload", methods=["GET", "POST"])
@login_required
def upload_file():
    if request.method == "POST":
        if 'file' not in request.files:
            flash('Nessun file selezionato', 'danger')
            return redirect(request.url)

        file = request.files['file']

        if file.filename == '':
            flash('Nessun file selezionato', 'danger')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            # Aggiungi user_id al nome del file per evitare conflitti
            user_id = session.get('user_id')
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{user_id}_{timestamp}_{filename}"

            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # Salva info nel database
            cursor = connect.cursor()
            cursor.execute("""
                INSERT INTO files_db (utente_id, filename, filepath, upload_date)
                VALUES (%s, %s, %s, NOW())
            """, [user_id, file.filename, filename])
            connect.commit()
            cursor.close()

            flash('File caricato con successo!', 'success')
            return redirect(url_for('storage'))
        else:
            flash('Tipo di file non consentito', 'danger')
            return redirect(request.url)

    return render_template("auth/upload.html", username=session.get('username'))

@app.route("/storage")
@login_required
def storage():
    user_id = session.get('user_id')
    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM files_db
        WHERE utente_id = %s
        ORDER BY upload_date DESC
    """, [user_id])
    files = cursor.fetchall()
    cursor.close()

    return render_template("auth/storage.html",
                          files=files,
                          username=session.get('username'))

@app.route("/download/<int:file_id>")
@login_required
def download_file(file_id):
    user_id = session.get('user_id')
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM files_db WHERE id = %s AND utente_id = %s", [file_id, user_id])
    file_record = cursor.fetchone()
    cursor.close()

    if not file_record:
        flash('File non trovato', 'danger')
        return redirect(url_for('storage'))

    from flask import send_from_directory
    return send_from_directory(app.config['UPLOAD_FOLDER'],
                              file_record['filepath'],
                              as_attachment=True,
                              download_name=file_record['filename'])

@app.route("/profilo")
@login_required
def profilo():
    user_id = session.get('user_id')
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users_db WHERE id = %s", [user_id])
    user = cursor.fetchone()
    cursor.close()

    return render_template("auth/profilo.html", user=user, username=session.get('username'))

@app.route("/appunti", methods=["GET", "POST"])
@login_required
def appunti():
    user_id = session.get('user_id')

    if request.method == "POST":
        titolo = request.form.get('titolo')
        contenuto = request.form.get('contenuto')

        cursor = connect.cursor()
        cursor.execute("""
            INSERT INTO appunti_db (utente_id, titolo, contenuto, data_creazione)
            VALUES (%s, %s, %s, NOW())
        """, [user_id, titolo, contenuto])
        connect.commit()
        cursor.close()

        flash('Appunto salvato con successo!', 'success')
        return redirect(url_for('appunti'))

    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM appunti_db
        WHERE utente_id = %s
        ORDER BY data_creazione DESC
    """, [user_id])
    notes = cursor.fetchall()
    cursor.close()

    return render_template("auth/appunti.html",
                          notes=notes,
                          username=session.get('username'))

@app.route("/job_applications", methods=["GET", "POST"])
@login_required
def job_applications():
    user_id = session.get('user_id')

    if request.method == "POST":
        azienda = request.form.get('azienda')
        posizione = request.form.get('posizione')
        stato = request.form.get('stato', 'INVIATA')
        note = request.form.get('note')

        cursor = connect.cursor()
        cursor.execute("""
            INSERT INTO job_applications_db (utente_id, azienda, posizione, stato, note, data_invio)
            VALUES (%s, %s, %s, %s, %s, NOW())
        """, [user_id, azienda, posizione, stato, note])
        connect.commit()
        cursor.close()

        flash('Application salvata con successo!', 'success')
        return redirect(url_for('job_applications'))

    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM job_applications_db
        WHERE utente_id = %s
        ORDER BY data_invio DESC
    """, [user_id])
    applications = cursor.fetchall()
    cursor.close()

    return render_template("auth/job_applications.html",
                          applications=applications,
                          username=session.get('username'))

@app.route("/admin/gestione_studenti")
@login_required
def gestione_studenti():
    if session.get('ruolo', '').upper() == 'UTENTE':
        flash('Accesso negato', 'danger')
        return redirect(url_for('index'))

    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT u.id, u.nome, u.cognome, u.email, u.data_registrazione,
               COUNT(DISTINCT i.corso_id) as num_corsi
        FROM users_db u
        LEFT JOIN iscrizioni_db i ON u.id = i.utente_id
        WHERE u.ruolo = 'UTENTE'
        GROUP BY u.id
        ORDER BY u.data_registrazione DESC
    """)
    studenti = cursor.fetchall()
    cursor.close()

    return render_template("auth/gestione_studenti.html",
                          studenti=studenti,
                          username=session.get('username'))

@app.route("/progressi")
@login_required
def progressi():
    user_id = session.get('user_id')

    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT c.corso, c.categoria, i.data_iscrizione,
               COUNT(v.id) as num_valutazioni,
               AVG(v.voto) as media_voti
        FROM iscrizioni_db i
        INNER JOIN courses_db c ON i.corso_id = c.id
        LEFT JOIN valutazioni_db v ON i.id = v.iscrizione_id
        WHERE i.utente_id = %s AND i.completato = 0
        GROUP BY i.id
    """, [user_id])
    progressi_corsi = cursor.fetchall()
    cursor.close()

    return render_template("auth/progressi.html",
                          progressi=progressi_corsi,
                          username=session.get('username'))

@app.route("/pagamenti")
@login_required
def pagamenti():
    user_id = session.get('user_id')

    cursor = connect.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.*, c.corso, c.prezzo as prezzo_corso
        FROM pagamenti_db p
        INNER JOIN courses_db c ON p.corso_id = c.id
        WHERE p.utente_id = %s
        ORDER BY p.data_pagamento DESC
    """, [user_id])
    pagamenti_list = cursor.fetchall()
    cursor.close()

    return render_template("auth/pagamenti.html",
                          pagamenti=pagamenti_list,
                          username=session.get('username'))

@app.route("/effettua_pagamento/<int:corso_id>", methods=["POST"])
@login_required
def effettua_pagamento(corso_id):
    user_id = session.get('user_id')

    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses_db WHERE id = %s", [corso_id])
    corso = cursor.fetchone()

    if not corso:
        flash('Corso non trovato', 'danger')
        return redirect(url_for('corsi'))

    # Controlla se il pagamento esiste già
    cursor.execute("""
        SELECT * FROM pagamenti_db
        WHERE utente_id = %s AND corso_id = %s
    """, [user_id, corso_id])
    pagamento_esistente = cursor.fetchone()

    if pagamento_esistente:
        flash('Hai già effettuato il pagamento per questo corso', 'warning')
        cursor.close()
        return redirect(url_for('pagamenti'))

    # Crea il pagamento
    metodo = request.form.get('metodo_pagamento', 'CARTA')
    cursor.execute("""
        INSERT INTO pagamenti_db (utente_id, corso_id, importo, stato, metodo_pagamento)
        VALUES (%s, %s, %s, 'COMPLETATO', %s)
    """, [user_id, corso_id, corso['prezzo'], metodo])
    connect.commit()
    cursor.close()

    flash('Pagamento effettuato con successo!', 'success')
    return redirect(url_for('pagamenti'))

if __name__ == "__main__":
    app.run(debug=True)
