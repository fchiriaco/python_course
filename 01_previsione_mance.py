#importiamo le librerie che ci servono
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

#carichiamo il dataset in un dataframe pandas
tips = pd.read_csv("mance.csv")
#dividiamo i dati in features (caratteristiche) e target (obiettivo)
X = tips[["total_bill","size"]]
y = tips["tip"]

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

#creiamo un dataframe completamente nuovo per fare una previsione
new = pd.DataFrame({"total_bill": [25.0], "size": [3]})
print("previsione mancia: ", model.predict(new).round(2))

#calcoliamo il coefficiente R^2 indice di determinazione
print("R2 sui dati di test:", round(model.score(X_test, y_test), 4))
#stampa dei pesi dedotti e del bias (in pratica visualizziamo cosa ha appreso il modello)
print(model.coef_)
print(model.intercept_)

