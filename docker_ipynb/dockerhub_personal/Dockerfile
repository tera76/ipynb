FROM python:3.10-slim

WORKDIR /app/ipynb

# Dipendenze di sistema richieste da drawsvg/Cairo e dagli esempi LaTeX
RUN apt-get update && apt-get install -y --no-install-recommends \
    libcairo2 \
    libcairo2-dev \
    pkg-config \
    texlive-latex-base \
    texlive-latex-extra \
    texlive-fonts-recommended \
    pdf2svg \
    ffmpeg \
    fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

# Copia i file
COPY requirements.txt .
COPY entrypoint.sh .

# Installa le dipendenze
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Espone la porta di Jupyter
EXPOSE 8888

# Rendi eseguibile l'entrypoint
RUN chmod +x entrypoint.sh


# Entry point
ENTRYPOINT ["./entrypoint.sh"]

