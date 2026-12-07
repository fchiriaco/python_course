import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as snb

def intestazione(frase="",lunghezza=80,carattere="-"):
    if(not frase):
        print(f"{carattere*lunghezza}")
    else:
        print(f"{carattere*lunghezza}")
        print(f"{frase:^{lunghezza}}")
        print(f"{carattere*lunghezza}")



df = pd.read_csv("https://www.francescochiriaco.it/studenti3.csv",sep=";")

#puliamo i dati
df = df.dropna()


intestazione("Correlazione")
print(df[["ore_studio_settimanali","voto_precedente","voto_finale"]].corr())
intestazione()


#raggruppamento promossi con e senza supporto didattico
df1 = df[["supporto_didattico","voto_finale"]][df["voto_finale"] >=6]["supporto_didattico"].value_counts()

intestazione("Raggruppamento promossi con e senza supporto didattico")
print(df1)
intestazione()

#raggruppamento bocciati con e senza supporto didattico
df2 = df[["supporto_didattico","voto_finale"]][df["voto_finale"] < 6]["supporto_didattico"].value_counts()

intestazione("Raggruppamento bocciati con e senza supporto didattico")
print(df2)
intestazione()


#prepariamo dataframe per analizzare il rapporto tra promossi, bocciati e sostegno didattico
x = ["No","Si"]
y = [round(df1["No"]*100/(df1["No"]+df1["Si"]),2),round(df1["Si"]*100/(df1["No"]+df1["Si"]),2)]
dataf_promossi = pd.DataFrame({"supporto_didattico":x,"promossi":y})

y = [round(df2["No"]*100/(df2["No"]+df2["Si"]),2),round(df2["Si"]*100/(df2["No"]+df2["Si"]),2)]
dataf_bocciati = pd.DataFrame({"supporto_didattico":x,"bocciati":y})



# Impostazione dello stile generale
snb.set_theme(style="whitegrid", context="notebook")

# Creazione della figura
fig, ax = plt.subplots(3, 1, figsize=(11, 9))

# Palette colori
colore_promossi = "#2E86AB"
colore_bocciati = "#E76F51"

snb.barplot(
    data=dataf_promossi,
    x="supporto_didattico",
    y="promossi",
    hue="supporto_didattico",
    palette=[colore_promossi, "#65A9C7"],
    legend=False,
    ax=ax[0]
)

ax[0].set_title(
    "Alunni promossi",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax[0].set_xlabel("Supporto didattico ricevuto", fontsize=11)
ax[0].set_ylabel("% Alunni", fontsize=11)

# Valori sopra le barre
ax[0].bar_label(ax[0].containers[0], padding=4, fontsize=11)

# -------------------------------
# GRAFICO BOCCIATI
# -------------------------------

snb.barplot(
    data=dataf_bocciati,
    x="supporto_didattico",
    y="bocciati",
    hue="supporto_didattico",
    palette=[colore_bocciati, "#F2A18D"],
    legend=False,
    ax=ax[1]
)

ax[1].set_title(
    "Alunni bocciati",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax[1].set_xlabel("Supporto didattico ricevuto", fontsize=11)
ax[1].set_ylabel("% Alunni", fontsize=11)

ax[1].bar_label(ax[1].containers[0], padding=4, fontsize=11)

# -------------------------------
# GRAFICO CONFRONTO VOTI
# -------------------------------

snb.scatterplot( data=df,
    x="voto_precedente",
    y="voto_finale",
    ax=ax[2])
 
# -------------------------------
# RIFINITURE
# -------------------------------

for a in ax:
    a.spines["top"].set_visible(False)
    a.spines["right"].set_visible(False)
    a.grid(axis="y", alpha=0.3)
    a.set_axisbelow(True)

fig.suptitle(
    "Risultati scolastici e supporto didattico",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()
plt.show()




snb.countplot(data=df,x="eta")
plt.show()

snb.regplot(data=df,x="frequenza_percentuale",y="voto_finale")
plt.show()