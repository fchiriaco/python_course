#importiamo le librerie che ci servono
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#carichiamo il dataset in un dataframe pandas
tips = pd.read_csv("mance.csv")
#stampiamo le prime 5 righe del dataframe per cogliere la struttura
print(tips.head())
print("-"*50)
#controlliamo la forma del nostro dataframe (formato righe e colonne)
print("\nStruttura del dataframe (righe,colonne)")
print(tips.shape)

#visualizziamo le informazioni sulle tipologie di dati e se ci sono dati mancandi
print("\n")
print("-"*50)
tips.info()
print("-"*50)

#riassumiamo i dati
print("\n")
print("-"*50)
print(tips.describe())
print("-"*50)

#contare le categorie


print(tips["sex"].value_counts())
print(tips["day"].value_counts())
print(tips["smoker"].value_counts())
print(tips["time"].value_counts())

#Visualizzare i dati - conteggio  (istogramma)
sns.histplot(data=tips, x="total_bill", bins=20)
plt.title("Distribuzione totale conto")
plt.xlabel("Totale pagato")
plt.ylabel("conteggio")
plt.show()

#Visualizzare le relazioni scatterplot
sns.scatterplot(data=tips, x="total_bill", y="tip")
plt.title("Conti vs Mance")
plt.xlabel("Totale pagato")
plt.ylabel("Mancia")
plt.show()

#tracciare un grafico di conteggio
sns.countplot(data=tips, x="day")
plt.title("Nmero di tavoli per giorno")
plt.xlabel("Giorno")
plt.ylabel("N. Tavoli")
plt.show()

#Correlazioni tra caratteristiche numeriche
#Calcolare la tabella di correlazione
print("\n")
print("-"*50)
print(tips[["total_bill", "tip", "size"]].corr())

#Visualizzare le correlazioni con una mappa di calore
sns.heatmap(tips[["total_bill", "tip", "size"]].corr(), annot=True, cmap="coolwarm")
plt.title("Heatmap")
plt.show()

"""
Per esercitarsi:

Esercizio 1: 
Carica il tipsdataset e crea un istogramma della colonna tip con 15 intervalli. 

Esercizio 2: 

Crea un grafico a dispersione di size sull'asse x e total_bill sull'asse y, 
quindi calcola la correlazione tra size e total_bill.

"""