
# Meme Generator

Spletna aplikacija za ustvarjanje memov, razvita v okviru
predmeta Razvoj programske opreme (RPO).

## Opis projekta

Aplikacija omogoča nalaganje slike, dodajanje zgornjega
in spodnjega besedila, generiranje mema ter njegov prenos
v formatu PNG.

Glavni namen projekta je praktična uporaba Dockerja
in priprava izoliranega izvajalnega okolja.

## Uporabljene tehnologije

- Python 3.12
- Flask
- Pillow
- HTML
- CSS
- Docker
- Git in GitHub

## Funkcionalnosti

- Nalaganje slik v formatu JPG in PNG.
- Vnos zgornjega in spodnjega besedila.
- Generiranje mema.
- Prikaz rezultata v spletnem brskalniku.
- Prenos generirane slike v formatu PNG.

## Zagon aplikacije z Dockerjem

Za zagon mora biti nameščen in zagnan Docker.

### 1. Gradnja Docker slike

```bash
docker build -t meme-generator .
```

### 2. Zagon Docker kontejnerja

```bash
docker run -p 5000:5000 meme-generator
```

### 3. Dostop do aplikacije

V spletnem brskalniku odpremo:

http://localhost:5000

### 4. Preverjanje delovanja kontejnerja

```bash
docker ps
```

### 5. Zaustavitev aplikacije

V terminalu, v katerem teče aplikacija, pritisnemo Ctrl+C.

## Struktura projekta

- app.py - programska logika aplikacije
- requirements.txt - Python odvisnosti
- templates/index.html - spletni uporabniški vmesnik
- static/style.css - oblikovanje spletnega vmesnika
- Dockerfile - konfiguracija Docker slike
- .dockerignore - izključevanje nepotrebnih datotek
- .gitignore - izključevanje datotek iz verzioniranja
- README.md - dokumentacija projekta
