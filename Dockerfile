FROM python:3.11-slim

# Imposta la directory di lavoro
WORKDIR /app

# Copia i requirements
COPY requirements.txt .

# Installa le dipendenze
RUN pip install --no-cache-dir -r requirements.txt

# Copia l'applicazione
COPY . .

# Crea la directory uploads
RUN mkdir -p uploads

# Esponi la porta
EXPOSE 5000

# Variabili d'ambiente
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# Avvia l'applicazione
CMD ["python", "app.py"]
