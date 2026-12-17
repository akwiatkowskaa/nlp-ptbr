import os

import numpy as np

katalog_projektu = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pary_path = os.path.join(katalog_projektu, "data", "processed", "vo_pairs.txt")
czasowniki_path = os.path.join(katalog_projektu, "data", "processed", "vo_verbs.txt")
rzeczowniki_path = os.path.join(katalog_projektu, "data", "processed", "vo_nouns.txt")
wynik_path = os.path.join(katalog_projektu, "data", "processed", "kohonen_clusters.txt")
wykres_path = os.path.join(katalog_projektu, "data", "processed", "kohonen.png")

WIERSZE, KOLUMNY = 5, 10
EPOKI = 100
np.random.seed(0)


def wczytaj_liste(sciezka):
    with open(sciezka, "r", encoding="utf-8") as f:
        linie = f.read().splitlines()[4:]
    return [linia.split()[1] for linia in linie if linia.strip()]


czasowniki = wczytaj_liste(czasowniki_path)
rzeczowniki = wczytaj_liste(rzeczowniki_path)
idx_czas = {v: i for i, v in enumerate(czasowniki)}
idx_rzecz = {n: i for i, n in enumerate(rzeczowniki)}

# macierz: wiersz = rzeczownik, kolumna = czasownik, wartosc = liczba par
X = np.zeros((len(rzeczowniki), len(czasowniki)))
with open(pary_path, "r", encoding="utf-8") as f:
    for linia in f.read().splitlines()[6:]:
        pola = linia.split()
        if len(pola) != 3:  # sklejone smieciowe slowa, zawsze z liczba 1
            continue
        verbo, noun, ile = pola
        if verbo in idx_czas and noun in idx_rzecz:
            X[idx_rzecz[noun], idx_czas[verbo]] = int(ile)

# log + TF-IDF: oslabia czasowniki laczace sie ze wszystkim (fazer, dar)
X = np.log1p(X) * np.log(len(X) / np.count_nonzero(X, axis=0))
X = X / np.linalg.norm(X, axis=1, keepdims=True)

# siatka neuronow 5x10, wagi losowe o dlugosci 1
pozycje = np.array([(r, k) for r in range(WIERSZE) for k in range(KOLUMNY)])
W = np.random.rand(WIERSZE * KOLUMNY, len(czasowniki))
W = W / np.linalg.norm(W, axis=1, keepdims=True)

kroki = EPOKI * len(X)
krok = 0
for epoka in range(EPOKI):
    for i in np.random.permutation(len(X)):
        postep = krok / kroki
        eta = 0.5 * (1 - postep) + 0.01
        sigma = 3.0 * (1 - postep) + 0.5
        zwyciezca = np.argmax(W @ X[i])
        odl2 = np.sum((pozycje - pozycje[zwyciezca]) ** 2, axis=1)
        h = np.exp(-odl2 / (2 * sigma ** 2))
        W += eta * h[:, None] * (X[i] - W)
        krok += 1

zwyciezcy = np.argmax(X @ W.T, axis=1)

linie = []
linie.append(f"Siec Kohonena {WIERSZE}x{KOLUMNY}: {len(rzeczowniki)} rzeczownikow, {len(czasowniki)} czasownikow")
linie.append(f"Puste neurony: {sum(1 for j in range(len(W)) if not np.any(zwyciezcy == j))}")
linie.append("")
for j in range(len(W)):
    nalezace = [n for n, z in zip(rzeczowniki, zwyciezcy) if z == j]
    top_czas = [czasowniki[k] for k in np.argsort(-W[j])[:3]]
    linie.append(f"Neuron {pozycje[j][0]},{pozycje[j][1]}  ({len(nalezace)})  czasowniki: {', '.join(top_czas)}")
    linie.append("  " + ", ".join(nalezace))
    linie.append("")
with open(wynik_path, "w", encoding="utf-8") as f:
    f.write("\n".join(linie))

print(linie[0])
print(linie[1])
print(f"Zapisano: {wynik_path}")

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ile = np.bincount(zwyciezcy, minlength=len(W)).reshape(WIERSZE, KOLUMNY)
    plt.figure(figsize=(16, 7))
    plt.imshow(ile, cmap="Blues", vmax=ile.max() * 1.6)
    for j in range(len(W)):
        r, k = pozycje[j]
        if ile[r, k] == 0:
            continue
        nalezace = [n for n, z in zip(rzeczowniki, zwyciezcy) if z == j][:3]
        czas = czasowniki[np.argmax(W[j])]
        plt.text(k, r, f"{czas}\n" + "\n".join(nalezace) + f"\n({ile[r, k]})", ha="center", va="center", fontsize=7)
    plt.xticks([])
    plt.yticks([])
    plt.title("Siec Kohonena 5x10: najsilniejszy czasownik, 3 rzeczowniki, liczba slow")
    plt.tight_layout()
    plt.savefig(wykres_path, dpi=150)
    plt.close()
    print(f"Wykres: {wykres_path}")
except ImportError:
    print("Brak matplotlib, wykres pominiety.")
