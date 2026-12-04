import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate_svo as g
import pl_gloss as pl

RODZAJ = {"m": "m", "f": "f"}
NAZWA_TYPU = {"vt": "p", "vi": "n", "vr": "z"}

DETY = [
    ("brak", ""),
    ("określony — ten/ta", "def"),
    ("nieokreślony — jakiś/jakaś", "indef"),
    ("meu/minha — mój/moja", "meu"),
    ("nosso/nossa — nasz/nasza", "nosso"),
    ("este/esta — ten/ta (bliski)", "este"),
    ("esse/essa — ten/ta (dalszy)", "esse"),
    ("aquele/aquela — tamten/tamta", "aquele"),
    ("outro/outra — inny/inna", "outro"),
    ("algum/alguma — jakiś/jakaś", "algum"),
]

LICZBY = [("pojedyncza", "s"), ("mnoga", "p")]

CZASY = [
    "presente", "imperfeito", "perfeito", "mqp", "futuro",
    "perfeito_composto", "mqp_composto", "futuro_composto",
    "condicional", "condicional_composto",
]


def czytaj(prompt="> "):
    try:
        odp = input(prompt).strip()
    except EOFError:
        print()
        raise SystemExit
    if odp.lower() in ("q", "quit"):
        raise SystemExit
    return odp


def pokaz(pary):
    etykiety = [f"{i}. {nazwa}" for i, (nazwa, _) in enumerate(pary, 1)]
    szer = max(len(e) for e in etykiety) + 2
    if szer > 42:
        kolumny = 1
    elif len(pary) > 12:
        kolumny = 2
    else:
        kolumny = 1
    for i in range(0, len(etykiety), kolumny):
        print("".join(e.ljust(szer) for e in etykiety[i:i + kolumny]))


def wybierz(tytul, pary):
    print()
    print(tytul)
    pokaz(pary)
    while True:
        odp = czytaj()
        if odp.isdigit() and 1 <= int(odp) <= len(pary):
            return pary[int(odp) - 1][1]
        print("podaj numer z listy")


def tak_nie(pytanie):
    while True:
        odp = czytaj(pytanie + " [t/n] ").lower()
        if odp in ("t", "tak"):
            return True
        if odp in ("n", "nie"):
            return False
        print("t albo n")


def wybierz_zaimek():
    pary_czytelne = []
    for klucz, (forma, _, _, _num, _gen) in g.ZAIMKI.items():
        pary_czytelne.append((f"{forma} — {pl.ZAIMEK_MEN[klucz]}", klucz))
    return ("z", wybierz("Zaimek", pary_czytelne))


def wybierz_fraze(rzeczowniki, przymiotniki, tytul):
    pary = [(f"{noun} — {pl.RZECZ[noun][0]} ({RODZAJ[gen]})", noun) for noun, gen in rzeczowniki.items()]
    noun = wybierz(tytul, pary)
    num = wybierz("Liczba", LICZBY)
    det = wybierz("Rodzajnik albo zaimek przy rzeczowniku", DETY)
    adj_pary = [("brak", None)] + [(f"{adj} — {pl.PRZYM[adj][0]}", adj) for adj in przymiotniki]
    adj = wybierz("Przymiotnik (przed rzeczownikiem)", adj_pary)
    return ("f", noun, num, det, adj)


def wybierz_skladnik(rzeczowniki, przymiotniki, tytul):
    rodzaj = wybierz(tytul, [("zaimek", "z"), ("rzeczownik", "f")])
    if rodzaj == "z":
        return wybierz_zaimek()
    return wybierz_fraze(rzeczowniki, przymiotniki, "Rzeczownik")


def zloz(rzeczowniki, czasowniki, przymiotniki):
    pary_czas = [(f"{forma} — {pl.CZASOWNIKI[forma][0]} ({NAZWA_TYPU[typ]})", (forma, typ)) for forma, typ in czasowniki]
    verbo, typ = wybierz("Czasownik", pary_czas)

    imperatyw = wybierz("Tryb", [("oznajmujący", False), ("rozkazujący", True)])
    if imperatyw:
        czas = "presente"
        pytanie = False
    else:
        czas = wybierz("Czas", [(f"{pl.NAZWA_CZASU_PL[c]} ({g.NAZWA_CZASU[c]})", c) for c in CZASY])
        pytanie = tak_nie("Pytanie?")
    przeczenie = tak_nie("Przeczenie?")

    if typ == "vt":
        strona = wybierz("Strona", [("czynna", "czynna"), ("bierna", "bierna")])
    else:
        strona = "czynna"

    if imperatyw and strona == "czynna":
        podmiot = wybierz("Rozkaz do kogo (nie wchodzi do zdania)", [
            ("você — ty", ("z", "voce_m")),
            ("vocês — wy", ("z", "voces_m")),
        ])
    elif strona == "bierna":
        print("\nW biernej podmiotem jest dopełnienie (to, co się dzieje z rzeczą).")
        podmiot = wybierz_skladnik(rzeczowniki, przymiotniki, "Podmiot zdania biernego")
    else:
        podmiot = wybierz_skladnik(rzeczowniki, przymiotniki, "Podmiot")

    dopelnienie = None
    agens = None
    if typ == "vt" and strona == "czynna":
        dopelnienie = wybierz_skladnik(rzeczowniki, przymiotniki, "Dopełnienie")
    if strona == "bierna":
        agens = wybierz_skladnik(rzeczowniki, przymiotniki, "Agens (po por / pelo)")

    kwargs = dict(
        czas=czas, verbo=verbo, podmiot=podmiot,
        dopelnienie=dopelnienie, agens=agens,
        przeczenie=przeczenie, pytanie=pytanie, strona=strona,
        imperatyw=imperatyw,
    )
    po_portugalsku = g.zbuduj(rzeczowniki, zwrotny=(typ == "vr"), **kwargs)
    po_polsku = pl.przetlumacz(**kwargs)
    return f"{po_portugalsku}\n→ {po_polsku}"


def main():
    rzeczowniki = {forma: gen for forma, gen in g.wczytaj("nouns.txt")}
    czasowniki = [(forma, typ) for forma, typ in g.wczytaj("verbs.txt")]
    przymiotniki = [wiersz[0] for wiersz in g.wczytaj("adjectives.txt")]

    pl.sprawdz_slownik(rzeczowniki, czasowniki, przymiotniki)
    print("Składanie zdania SVO. Przy słowie jest polskie znaczenie. q kończy.")
    print("Typy czasowników: p - przechodni, n - nieprzechodni, z - zwrotny.")
    while True:
        print()
        print(zloz(rzeczowniki, czasowniki, przymiotniki))
        if not tak_nie("\nJeszcze raz?"):
            break


if __name__ == "__main__":
    main()
