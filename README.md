# QR Code Generator Template

Detta är en färdig mall för att generera anpassningsbara QR-koder med transparent bakgrund i Python.

## Förutsättningar

- Python 3.10 eller senare
- Paketet `qrcode` med stöd för Pillow

---

## Steg 1 – Installera Python

Om du inte redan har Python installerat kan du ladda ner det från:

https://www.python.org/downloads/

> **Tips:** Markera **Add Python to PATH** under installationen.

Kontrollera sedan att installationen lyckades:

```bash
python --version
```

---

## Steg 2 – Installera beroenden

Öppna Terminal (macOS/Linux) eller PowerShell/Kommandotolken (Windows) och kör:

```bash
python -m pip install "qrcode[pil]"
```

Detta installerar:

- `qrcode`
- `Pillow` (för att skapa och spara bilder)

---

## Steg 3 – Ladda ner projektet

Klona repot eller ladda ner ZIP-filen.

Placera dig sedan i projektmappen där filen `generate-qrcode.py` finns.

---

## Steg 4 – Lägg till din länk

Öppna `generate-qrcode.py`.

Leta upp raden:

```python
url = "Insert link here"
```

Byt ut den mot din egen länk eller text, till exempel:

```python
url = "https://din-hemsida.se"
```

---

## Steg 5 – Anpassa QR-koden (valfritt)

Du kan enkelt ändra färgerna.

### Svart QR-kod med transparent bakgrund

```python
img = qr.make_image(
    fill_color="black",
    back_color="transparent"
)
```

### Exempel på andra färger

```python
fill_color="blue"
fill_color="darkgreen"
fill_color="#ff5500"
```

Du kan använda vanliga färgnamn eller hex-färger.

---

## Steg 6 – Generera QR-koden

Öppna en terminal i projektmappen och kör:

```bash
python generate-qrcode.py
```

---

## Steg 7 – Klart!

När skriptet har körts skapas en fil med namnet:

```
qrcode.png
```

Filen sparas i samma mapp som skriptet och är redo att användas.

---

## Projektstruktur

```
.
├── generate-qrcode.py
├── README.md
└── qrcode.png (skapas automatiskt)
```

## Licens

Det här projektet är fritt att använda och modifiera.
Utvecklat av Saeed Farah, 2026.