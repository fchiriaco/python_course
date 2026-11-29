#gestione errori in python

#intercettare un ValueError
try:
    number = int(input("Inserisci un numero: "))
    print(f"il doppio di {number} è: {number * 2}")
except ValueError:
    print("Ciò che hai inserito non è un numero.")

print("Lo script continuerà da qui")

 #intercettare un errore FileNotFoundError
try:
    with open("data/missing_file.csv", "r") as f:
        content = f.read()
    print(f"Letti {len(content)} caratteri.")
except FileNotFoundError:
    print("Errore: il file non esiste.")

#Gestione di più tipi di eccezione
import csv
import json

data_file = "vendite.csv"

try:
    with open(data_file, "r") as f:
        content = f.read()
    parsed = json.loads(content)
    value = parsed["totale"]
except FileNotFoundError:
    print(f"Errore: '{data_file}' non è stato trovato.")
except json.JSONDecodeError:
    print("Errore: il il file no contiene dati validi per JSON.")
except KeyError as e:
    print(f"Errore: manca il valore chiave {e}.")

#Clausole else e finally

#else
try:
    with open("vendite.csv", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("File not found.")
    content = None
else:
    print(f"File letto con successo: {len(content)} caratteri.")
    print(f"Primi 50 caratteri: {content[:50]}")

#finally
connection = None
try:
    connection = open("vendite.csv", "r")
    data = connection.read()
    print("Dati caricati.")
except FileNotFoundError:
    print("File non trovato.")
finally:
    if connection:
        connection.close()
    print("Connessione al file chiusa.")


#sollevare le proprie eccezioni
def tasso_sconto(tasso):
    
    if not isinstance(tasso, (int, float)):
        raise TypeError("tasso deve essere un numero")
    if tasso < 0 or tasso >= 1:
        raise ValueError("tasso deve essere compreso tra  0 and 1")
    return tasso

try:
    r = tasso_sconto(1.5)
except ValueError as e:
    print(f"Tasso sconto non valido: {e}")
except TypeError as e:
    print(f"Errore di tipo: {e}")