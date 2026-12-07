import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#importiamo il dataset in un DataFrame pandas
df = pd.read_csv("https://www.francescochiriaco.it/studenti3.csv",delimiter=";")

#stampiamo le prime 2 righe
print(df.head(2))


#puliamo i dati
df = df.dropna()


#estraiamo una lista contenente gli indirizzi di studio presenti nel dataset
indirizzi = df["indirizzo"].unique().tolist()

#raggruppiamo gli studenti per indirizzo di studio e calcoliamo il numero totale di studenti per indirizzo
#num_studenti_per_indirizzo = df.groupby("indirizzo")['studente_id'].count()
num_studenti_per_indirizzo = df["indirizzo"].value_counts()
print(f"n. studenti per indirizzo:\n {num_studenti_per_indirizzo}\b")

#Calcoliamo la media di ore di studio settimanali per indirizzo
media_ore_studio_sett_indirizzo = round(df.groupby("indirizzo")['ore_studio_settimanali'].mean(),2)
print(f"Media ore studio settimanali per indirizzo\n {media_ore_studio_sett_indirizzo}\n")

#calcoliamo l'età media degli studenti per i 3 indirizzi
media_age_alunni_per_indirizzo =  round(df.groupby("indirizzo")["eta"].mean())
print(f"Media età alunni per indirizzo:\n {media_age_alunni_per_indirizzo}\n")

#calcolo medie voti iniziale e finale per indirizzi
medie_voti_indirizzo = round(df.groupby("indirizzo")[['voto_precedente',"voto_finale"]].mean(),2)
print(f"Media voti iniziali e finali per indirizzo\n {medie_voti_indirizzo}\n")

#creiamo un dataframe formato dalle series studente_id e voto_finale (che arrotondiamo con l'uso della ufunc)
df_rounded = np.round(df[["studente_id","voto_finale"]])
#creiamo il dataframe che fa il conteggio di quanti studenti hanno preso un certo voto
count_voti = df_rounded.groupby("voto_finale")["studente_id"].count().to_frame(name="N. studenti").reset_index()
print(count_voti)

print(df.describe()[1:])
"""
plt.title("Confronto voto iniziale e finale per indirizzo")
#plt.xlabel("Indirizi studio")
plt.ylabel("Voto")
plt.plot(medie_voti_indirizzo["voto_precedente"])
plt.plot(medie_voti_indirizzo["voto_finale"])
plt.show()
"""

Xtec = df[df["indirizzo"] =="Tecnico"]["ore_studio_settimanali"]
ytec = df[df["indirizzo"] =="Tecnico"]["voto_finale"]
plt.figure(figsize=(12,8))
plt.subplot(2, 2, 1)
plt.xlabel("Tecnico")
plt.scatter(Xtec,ytec)
Xliceo = df[df["indirizzo"] =="Liceo"]["ore_studio_settimanali"]
yliceo = df[df["indirizzo"] =="Liceo"]["voto_finale"]
plt.subplot(2, 2, 2)
plt.xlabel("Liceo")
plt.scatter(Xliceo,yliceo)
Xprof = df[df["indirizzo"] =="Professionale"]["ore_studio_settimanali"]
yprof = df[df["indirizzo"] =="Professionale"]["voto_finale"]
plt.subplot(2, 2, 3)
plt.xlabel("Professionale")
plt.scatter(Xprof,yprof)
plt.show()

