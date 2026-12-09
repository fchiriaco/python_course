#Lettura e scrittura di file di testo

#scrittura
with open("note.txt", "w") as f:
    f.write("Linea 1\n")
    f.write("Linea 2\n")
    f.write("Linea 3\n")

print("Il file è stato scritto correttamente.")

#lettura con gestione di eventuali errori
try:
    with open("note.txt","r") as f:
        contenuto = f.read()
except FileNotFoundError:
    print("Il file non esiste")
else:
    print(f"Contenuto del file:\n{contenuto}")


#lettura con iterazione delle linee
try:
    with open("note.txt","r") as f:
        print("Stampo le righe una per volta")
        for riga in f:
            print(riga.strip())
except FileNotFoundError:
    print("Il file non esiste")

#leggere file csv con DictReader()
import csv
from datetime import  datetime 
#scriviamo una funzione che formatti la data

def format_date(data_str):
    #convertiamo la stringa in un oggetto datetime
    data_obj = datetime.strptime(data_str,"%Y-%m-%d")
    #ritorniamo al chiamante la stringa formattata in giorno-mese-anno
    return data_obj.strftime("%d-%m-%Y")
try:
    with open("vendite.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"{format_date(row['data'])} | {row['prodotto']} | Qty: {row['qta']}")
except FileNotFoundError:
    print("Il file non esiste")

"""calcoliamo un po' di cose - qui non ho usato la gestione degli errori per rendere il codice più snello, 
ma in casi reali va fatto"""

import csv

with open("vendite.csv", "r") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

totale_vendite = sum(int(r["qta"]) * int(r["prezzo_unitario"]) for r in rows)
print(f"Totale vendite: Euro {totale_vendite:,.0f}")
print(f"Numero Totale Transazioni: {len(rows)}")

#scrittura di file csv
import csv

vendite = [
    {"categoria": "Electronica", "guadagno": 1905, "transazioni": 4},
    {"categoria": "Alimentari", "guadagno": 200, "transazioni": 18},
    {"categoria": "Cosmetici", "guadagno": 1340, "transazioni": 50},
    {"categoria": "Libri", "guadagno": 255, "transazioni": 5},
]

with open("riepiloghi_vendite.csv", "w", newline="") as f:
    fieldnames = ["categoria", "guadagno", "transazioni"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(vendite)

print("File con il riepilogo delle vendite salvato correttamente")
