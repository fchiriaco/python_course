#importiamo le librerie che ci servono
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as snb
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


df = pd.read_csv("studenti3.csv",sep=";")

#puliamo i dati
df = df.dropna()
print(df[["ore_studio_settimanali","frequenza_percentuale","voto_precedente","voto_finale"]].head())
#dividiamo i dati in features (caratteristiche) e target (obiettivo)
X = df[["ore_studio_settimanali","frequenza_percentuale","voto_precedente"]]
y = df["voto_finale"]

#dividiamo i dati in dati di training e dati di test
X_train,X_test,y_train,y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#scegliamo un modello
model = LinearRegression()
#addestriamo il modello
model.fit(X_train,y_train)
#previsione sui dati di test
predicts = model.predict(X_test)
#confronto valori previsti vs valori reali
print("Previsioni: ",predicts[:5].round(2))
print("valori reali: ",y_test[:5].values)


new = pd.DataFrame({"ore_studio_settimanali": [6],"frequenza_percentuale":[70],"voto_precedente":[5]})
print(new)
print("previsione voto finale: ", model.predict(new).round(2))

#calcoliamo il coefficiente R^2 indice di determinazione
print()
print("R2 sui dati di test:", round(model.score(X_test, y_test), 4))
#stampa dei pesi dedotti e del bias (in pratica visualizziamo cosa ha appreso il modello)
print("Coefficienti (pesi calcolati dal modello)")
print(model.coef_)
print("Intercetta (bias)")
print(model.intercept_)

x = np.arange(0,len(y_test))

plt.scatter(x,predicts,color="green")
plt.scatter(x,y_test,color="red")
#plt.scatter(y_test,predicts)
plt.show()
