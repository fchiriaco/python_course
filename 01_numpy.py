#importiamo le due librerie
import numpy as np
import pandas as pd

#array numpy
import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(a)
print(type(a))

#operazioni vettoriali
print(a * 2)
print(a + 10)

print("media:", a.mean(), "somma:", a.sum(), "max:", a.max(), "min", a.min())

#matrici (vettori 2D)
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m)
print("shape:", m.shape)

#esempi

#crea un array di 5 elementi inizializzati a 0
a = np.zeros(5)
print(a)
# [0. 0. 0. 0. 0.]

#crea un array di 5 elementi inizializzati a 1
a = np.ones(5)
print(a)
# [1. 1. 1. 1.]

#sequenza con passo
a = np.arange(0, 10, 2)
print(a)
# [0 2 4 6 8]

#valori equidistanti
a = np.linspace(0, 10, 5)
print(a)
# [ 0.   2.5  5.   7.5 10. ]

m = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(m.ndim)
print(m.shape)
print(m.size)

#modificare la forma con reshape()
a = np.arange(1, 7)
print(a)
m = a.reshape(2, 3)
print(m)

#Indici, slicing e modifica degli elementi
a = np.array([10, 20, 30, 40, 50])

print(a[0])   # 10
print(a[2])   # 30
print(a[-1])  # 50

a[1] = 99

print(a)
# [10 99 30 40 50]

#slicing
a = np.array([10, 20, 30, 40, 50, 60])

print(a[1:4])
# [20 30 40]

print(a[:3])
# [10 20 30]

print(a[::2])
# [10 30 50]

#Accedere a una matrice
m = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(m[0, 1])  # 20
print(m[2, 0])  # 70

#selezione di un'intera riga
print(m[1, :])
# [40 50 60]

#selezione di un'intera colonna
print(m[:, 2])
# [30 60 90]

#selezione di un intero blocco della matrice
print(m[0:2, 1:3])

"""
[[20 30]
 [50 60]]
"""

#Operazioni matematiche sugli array

import numpy as np

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

#operazioni elemento per elemento
print(a + b)   # [11 22 33]
print(a - b)   # [ 9 18 27]
print(a * b)   # [10 40 90]
print(a / b)   # [10. 10. 10.]
print(a ** 2)  # [100 400 900]

#operazioni matematiche
a = np.array([1, 4, 9, 16])

print(np.sqrt(a))
# [1. 2. 3. 4.]

print(np.power(a, 2))
# [  1  16  81 256]

print(np.log(a))
print(np.exp(a))

#calcoli statistici
voti = np.array([6, 7, 8, 5, 9, 7, 10, 6])

print("Somma:", np.sum(voti))
print("Media:", np.mean(voti))
print("Minimo:", np.min(voti))
print("Massimo:", np.max(voti))
print("Mediana:", np.median(voti))
print("Deviazione standard:", np.std(voti))

#Eseguire calcoli per riga o colonna
voti = np.array([
    [6, 8],
    [7, 9],
    [5, 6]
])

print(np.mean(voti))
# 6.833333...

print(np.mean(voti, axis=0))
# [6.  7.666666...]

print(np.mean(voti, axis=1))
# [7. 8. 5.5]

#filtrare i dati in base alle condizioni
temperature = np.array([12, 18, 25, 30, 16, 32])

alte = temperature > 25

print(alte)
# [False False False True False True]

print(temperature[alte])
# [30 32]

#più condizioni
selezione = temperature[
    (temperature >= 15) & (temperature <= 30)
]

print(selezione)
# [18 25 30 16]

#Sostituire i valori che rispettano una condizione
voti = np.array([4, 6, 8, 3, 9])

risultato = np.where(voti >= 6, "Sufficiente", "Insufficiente")

print(risultato)

#['Insufficiente' 'Sufficiente' 'Sufficiente' 'Insufficiente' 'Sufficiente']

#operazioni con le matrici
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print(A + B)

"""
Risultato: 
[[ 6  8]
 [10 12]]
"""

#prodotto elemento per elemento
print(A * B)
#prodotto matriciale
print(A @ B)

#trasposta di una matrice
A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(A.T)

#risolvere un sistema lineare

A = np.array([
    [2, 1],
    [1, 3]
])

b = np.array([5, 7])

soluzione = np.linalg.solve(A, b)

print(soluzione)
# [1.6 1.8]


#numeri casuali
rng = np.random.default_rng(42)
print(rng.random(5))


#interi casuali
rng = np.random.default_rng(42)
lanci_dadi = rng.integers(1, 7, size=10)
print(lanci_dadi)


#esempio 5 studenti voti in 3 materie
import numpy as np
voti = np.array([
    [6, 7, 8],
    [5, 6, 7],
    [9, 8, 10],
    [4, 5, 6],
    [7, 8, 7]
])
#Media di ogni studente
medie_studenti = np.mean(voti, axis=1)
# Media di ogni verifica
medie_verifiche = np.mean(voti, axis=0)
# Media complessiva
media_classe = np.mean(voti)
# Studenti con media almeno pari a 7
promossi = medie_studenti >= 7
print("Medie degli studenti:")
print(np.round(medie_studenti, 2))
print("Medie delle verifiche:")
print(np.round(medie_verifiche, 2))
print("Media della classe:")
print(round(media_classe, 2))
print("Studenti con media almeno pari a 7:")
print(np.where(promossi)[0] + 1)

#correzione dei voti
voti_corretti = np.minimum(voti + 1, 10)

print(voti_corretti)
