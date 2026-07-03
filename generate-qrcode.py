import qrcode

url = "Insert link here"
img_file = "./qrcode.png"

# Skapa ett QRCode-objekt
qr = qrcode.QRCode()
qr.add_data(url)

# Generera bilden med transparent bakgrund
img = qr.make_image(fill_color="black", back_color="transparent")

# Spara QR-koden som en PNG-fil
img.save(img_file)