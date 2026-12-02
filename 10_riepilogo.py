#Riepilogando

"""
    Iniziamo:
    Il programma, utilizzando l'istruzione input, chiede all'utente di inserire 2 valori interi
"""

#richiesta di un intero
a = input("Scrivi un numero intero a piacere: ")

#conversione del valore letto che come sappiamo è di tipo stringa in intero
a = int(a)

#seconda richiesta di un intero
b = input("Scrivi un numero intero a piacere: ")

#conversione del valore letto che come sappiamo è di tipo stringa in intero
b = int(b)

#operazioni tra i 2 numeri

ris_div_int = a//b
ris_div_dec = a/b
ris_prod = a*b
ris_somma = a+b
ris_sub = a-b
ris_modulo = a%b
ris_potenza = a**b

#stampa dei risultati a video
print(f"\nDivisione intera a//b = {ris_div_int}")
print(f"\nDivisione decimale a/b = {ris_div_dec:.2f}")
print(f"\nProdotto a*b = {ris_prod}")
print(f"\nSomma a+b = {ris_somma}")
print(f"\nSttrazione a-b = {ris_sub}")
print(f"\nCalcolo resto della divisione a%b = {ris_modulo}")
print(f"\nPotenza a**b = {ris_potenza}")

#test sui numeri dati per ripassare le istruzioni di selezione
#scopriamo se il primo numero è divisibile per il secondo

resto = a%b
if(resto == 0):
    print(f"\n{a} è divisibile per {b}")
else:
    print(f"\n{a} non è divisibile per {b}\n")

#stringhe
frase = input("Scrivi una frase che contenga almeno 3 parole: ")

#dividiamo la frase nelle singole parole che la compongono
parole = frase.split()

#ecco la lista delle parole
print(f"\nParole in frase: {parole}")

#stampiamo il quinto carattere della frase
print("\nQuinto carattere della frase immessa: ", frase[4])

#la frase in maiuscolo
print("\nFrase in maiuscolo",frase.upper())

#frase con le prime lettere in maiuscolo
print("\nFrase con le prime lettere in maiuscolo",frase.title())

#scorriamo le parole che compongono la frase e se troviamo la parola casa usciamo e stampiamo trovata
#se siamo arrivati alla fine senza trovarla stampiamo non trovata
search = "casa"
trovata = False
for p in parole:
    if(search.upper() == p.upper()):
        trovata = True
        print(f"\nLa frase che hai scritto contiene la parola {search}")
        break
if(not trovata):
    print(f"\nLa frase che hai scritto non contiene la parola {search}\n")


#ciclo for stampiamo i numeri pari

for i in range(10,21,2):
    print(i,"\n")

#stampiamo l'elenco delle parole trovate
for i,p in enumerate(parole):
    print(f"{i +1}. {p}")









