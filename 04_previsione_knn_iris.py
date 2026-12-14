import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

#leggiamo il dataset
df = pd.read_csv("iris2.csv")

#descrizione delle specie di iris, visto che nel dataset vengono classificate con 0,1,2
specie = ['setosa','versicolor','virginica']

#separazione tra features (caratteristiche) e target (obiettivo)
X=df.drop(columns=["specie"])
y = df["specie"]

#separazione tra dati di addestramento e dati di test  (80% addestramento, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

#addestramento
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

#stampa accuratezza del modello previsionale sui dati di test
print("Accuratezza knn:", round(accuracy_score(y_test, knn.predict(X_test)), 4))


#prova su valori diversi di k
for k in [1, 3, 5, 7, 9]:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    print(f"k={k} accuracy:", round(accuracy_score(y_test, model.predict(X_test)), 4))

