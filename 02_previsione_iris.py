#importiamo le librerie necessarie
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

#leggiamo il csv e trasformiamolo in dataframe
df = pd.read_csv("iris2.csv")
specie = ['setosa','versicolor','virginica']

#dividere le features dal target
X = df.drop(columns=["specie"])
y = df["specie"]

#suddividere i dati in dati di addestramento e dati di test
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)

#creiamo il modello di regressione e addestriamolo
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)


#valutare il modello facendo previsioni sui dati di test che abbiamo opportunamente separato e che non conosce
predictions = model.predict(X_test)
print("accuratezza:", round(accuracy_score(y_test, predictions), 4))

#matrice di confusione
print(specie)
print(confusion_matrix(y_test, predictions))

#report di classificazione
print(classification_report(y_test, predictions, target_names=specie))

#previsione su un nuovo fiore
new = pd.DataFrame([{
    "sepal_length": 5.1, "sepal_width": 3.5,
    "petal_length": 1.4, "petal_width": 0.2
}])

classe_prevista = model.predict(new)
print("classe prevista:", classe_prevista)
print("nome classe prevista:", specie[classe_prevista[0]])

#probabilità della previsione
print("probabilità:", model.predict_proba(new).round(3))


