#importiamo le librerie numpy e pandas
import numpy as np
import pandas as pd

#Le series di pandas
import pandas as pd

s = pd.Series([15, 27, 45], index=["Anna", "Mario", "Carmelo"])
print(s)

#i DataFrame pandas
data = {
            "name": ["Anna", "Giulio", "Federico", "Daniele"],
            "age": [23, 35, 29, 42],
            "city": ["Roma", "Roma", "Vicenza", "Napoli"],
            "score": [90, 85, 95, 70],
        }
df = pd.DataFrame(data)
print(df)

#Esaminare il DataFrame
print(df.shape)
print(df.columns.tolist())

#selezionare colonne e righe
print(df["name"]) #stampa una serie con i nomi
print(df[["name", "score"]]) #stampa un dataset con nome e score

#Selezionare le righe con loc e iloc
print(df.loc[0])
print(df.iloc[0:2])

#filtrare i dati in base a determinate condizioni
print(df[df["score"] >= 35])
print(df[(df["score"] >= 80) & (df["city"] == "Roma")])

#Aggiunta di colonne e riepilogo dei dati
df["passed"] = df["score"] >= 80
print(df)

#Riassumere con describe
print(df.describe())

#Caricamento dei dati da un file CSV
df = pd.read_csv("studenti.csv",delimiter=";")
df.head()





