# Uporabimo uradno osnovno Docker sliko s Pythonom 3.12.
FROM python:3.12-slim

# Nastavimo delovno mapo znotraj kontejnerja.
WORKDIR /app

# Nastavimo okoljske spremenljivke.
ENV PORT=5000
ENV PYTHONUNBUFFERED=1

# Namestimo pisavo za dodajanje besedila na slike.
RUN apt-get update && \
    apt-get install -y --no-install-recommends fonts-dejavu-core && \
    rm -rf /var/lib/apt/lists/*

# Kopiramo datoteko s seznamom odvisnosti.
COPY requirements.txt .

# Namestimo potrebne Python knjižnice.
RUN pip install --no-cache-dir -r requirements.txt

# Kopiramo preostale datoteke projekta.
COPY . .

# Določimo vrata, na katerih deluje aplikacija.
EXPOSE 5000

# Določimo ukaz za zagon aplikacije.
CMD ["python", "app.py"]
