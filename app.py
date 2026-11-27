import os
import base64
from io import BytesIO

from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont, ImageOps

# Ustvarimo Flask aplikacijo.
app = Flask(__name__)

# Omejimo velikost naložene datoteke na 10 MB.
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


# Funkcija za risanje besedila na sliko.
def dodaj_besedilo(slika, besedilo, zgoraj):

    if not besedilo.strip():
        return

    risanje = ImageDraw.Draw(slika)

    sirina, visina = slika.size

    # Besedilo pretvorimo v velike črke.
    besedilo = besedilo.upper()

    # Velikost pisave prilagodimo velikosti slike.
    velikost = max(12, int(sirina * 0.08))

    # Uporabimo pisavo, ki bo nameščena v Docker okolju.
    pot_pisave = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

    pisava = ImageFont.truetype(pot_pisave, velikost)

    # Zmanjšujemo pisavo, dokler se besedilo ne prilega sliki.
    while risanje.textlength(besedilo, font=pisava) > sirina * 0.9 and velikost > 1:
        velikost -= 1
        pisava = ImageFont.truetype(pot_pisave, velikost)

    # Določimo položaj besedila.
    x = sirina / 2

    if zgoraj:
        y = visina * 0.04
        sidro = "mt"
    else:
        y = visina * 0.96
        sidro = "mb"

    # Narišemo belo besedilo s črnim robom.
    risanje.text(
        (x, y),
        besedilo,
        font=pisava,
        fill="white",
        stroke_width=max(1, velikost // 15),
        stroke_fill="black",
        anchor=sidro
    )


# Glavna spletna stran sprejema GET in POST zahteve.
@app.route("/", methods=["GET", "POST"])
def index():

    meme = None
    napaka = None

    # POST zahteva se izvede ob oddaji obrazca.
    if request.method == "POST":

        try:
            # Prejmemo sliko in besedilo iz HTML obrazca.
            datoteka = request.files.get("slika")
            zgornji_tekst = request.form.get("zgornji_tekst", "")
            spodnji_tekst = request.form.get("spodnji_tekst", "")

            # Preverimo, ali je uporabnik izbral sliko.
            if not datoteka or not datoteka.filename:
                raise ValueError("Prosimo, izberite sliko.")

            # Omejimo dolžino besedila.
            if len(zgornji_tekst) > 100 or len(spodnji_tekst) > 100:
                raise ValueError("Besedilo je lahko dolgo največ 100 znakov.")

            # Odpremo sliko s knjižnico Pillow.
            with Image.open(datoteka.stream) as original:

                # Dovolimo samo slike JPEG in PNG.
                if original.format not in ("JPEG", "PNG"):
                    raise ValueError("Dovoljene so samo slike JPG in PNG.")

                # Popravimo orientacijo in pretvorimo sliko v RGB.
                slika = ImageOps.exif_transpose(original).convert("RGB")

            # Omejimo dimenzije slike.
            slika.thumbnail((1600, 1600))

            # Dodamo zgornje in spodnje besedilo.
            dodaj_besedilo(slika, zgornji_tekst, True)
            dodaj_besedilo(slika, spodnji_tekst, False)

            # Generirano sliko shranimo v pomnilnik.
            pomnilnik = BytesIO()
            slika.save(pomnilnik, format="PNG")

            # Sliko pretvorimo v Base64 za prikaz v HTML.
            meme = base64.b64encode(
                pomnilnik.getvalue()
            ).decode("utf-8")

        except ValueError as e:
            napaka = str(e)

        except Exception:
            napaka = "Napaka pri obdelavi slike."

    # Prikažemo HTML stran z rezultatom ali napako.
    return render_template(
        "index.html",
        meme=meme,
        napaka=napaka
    )


# Obravnava prevelikih datotek.
@app.errorhandler(413)
def prevelika_datoteka(napaka):
    return render_template(
        "index.html",
        meme=None,
        napaka="Datoteka je prevelika. Največja velikost je 10 MB."
    ), 413


# Zagon aplikacije.
if __name__ == "__main__":

    # Preberemo port iz okoljske spremenljivke.
    port = int(os.environ.get("PORT", 5000))

    # Omogočimo dostop do aplikacije izven Docker kontejnerja.
    app.run(host="0.0.0.0", port=port)
