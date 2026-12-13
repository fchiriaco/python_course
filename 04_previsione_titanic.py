import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report


#leggiamo il dataset e convertiamolo in DataFrame
titanic = pd.read_csv("titanic_new.csv")

#selezioniamo le colonne più interessanti e creiamo un nuovo DataFrame
df = titanic[["survived", "pclass", "sex", "age", "sibsp", "parch", "fare", "embarked"]].copy()

#stampiamo le prime 2 righe per prendere visione della struttura
print("-"*80)
print(f"{"Struttura del DataFrame":^80}")
print("-"*80)
print(df.head(2))
print("-"*80)

#analizziamo i tassi di sopravvivenza: generale,per sesso e per classe di viaggio
print(f"{"Analisi tassi di sopravvivenza":^80}")
print("-"*80)
tasso_sopravvivenza = round(df["survived"].mean(), 4)
print("\nTasso sopravvivenza sul totale dei viaggiatori:", tasso_sopravvivenza)
print(f"\n{"Tasso sopravvivenza per sesso":<80}")
print(titanic.groupby("sex")["survived"].mean().round(4))
print(f"\n{"Tasso sopravvivenza per classe di viaggio":<80}")
print(titanic.groupby("pclass")["survived"].mean().round(4))

#troviamo i dati mancanti
print("\nIndividuazione dei dati mancanti")
print(df.isnull().sum())

#riempiamo i dati mancanti: per l'età scegliamo la mediana, per il porto d'imbarco scegliamo il porto dal quale è partita più gente
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

#dopo aver aggiustato le cose
print("\nPost modifica")
print(df.isnull().sum())

#codifichiamo le variabili categoriche
df["sex"] = df["sex"].map({"male": 0, "female": 1})

df = pd.get_dummies(df, columns=["embarked"], drop_first=True)
bool_cols = df.select_dtypes("bool").columns
df[bool_cols] = df[bool_cols].astype(int)
print()
print(df.columns.tolist())

#dividiamo le caratteristiche(features) dall'obiettivo (target)
X = df.drop(columns="survived")
y = df["survived"]

#dividiamo i dati in dati di training e dati di test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

#scaling delle features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


#utilizziamo i tre modelli per fare addestramento e previsione

models = {
    "LogisticRegression": LogisticRegression(max_iter=1000),
    "DecisionTree": DecisionTreeClassifier(max_depth=4, random_state=42),
    "KNN": KNeighborsClassifier(n_neighbors=5),
}


for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    prediction = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, prediction)
    print(f"{name}: {round(acc, 4)}")

#valutazione più approfondita del modello che è risultato migliore
best_model = KNeighborsClassifier(n_neighbors=5).fit(X_train_scaled, y_train)
predictions = best_model.predict(X_test_scaled)

from sklearn.metrics import confusion_matrix
cm = confusion_matrix(y_test, predictions)

print("\nMatrice di confusione")
print(cm)


#rapporto di classificazione
print("\nRapporto di classificazione")
print(classification_report(y_test, predictions, target_names=["Non sopravvissuti", "Sopravvissuti"]))


#previsione su dati relativi a nuovi passeggeri
# Uomo di 25 anni, terza classe, biglietto economico,
passenger_1 = pd.DataFrame([{
    "pclass": 3, "sex": 0, "age": 25, "sibsp": 0, "parch": 0,
    "fare": 7.25, "embarked_Q": 0, "embarked_S": 1
}])

# Donna di 30 anni, prima classe, Biglietto costoso
passenger_2 = pd.DataFrame([{
    "pclass": 1, "sex": 1, "age": 30, "sibsp": 0, "parch": 0,
    "fare": 100.0, "embarked_Q": 0, "embarked_S": 0
}])

for name, p in [("Terza classe", passenger_1), ("Prima classe", passenger_2)]:
    p_scaled = scaler.transform(p)
    pred = best_model.predict(p_scaled)[0]
    proba = best_model.predict_proba(p_scaled)[0].round(3)
    risultato = "Sopravvissuto" if pred == 1 else "Non sopravvissuto"
    print(f"{name}: {risultato} (probabilità non sopravvissuto/sopravvissuto: {proba})")