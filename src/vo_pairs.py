import os
from collections import Counter

import spacy

katalog_projektu = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
input_path = os.path.join(katalog_projektu, "data", "raw", "leipzig", "por-br_newscrawl_2011_1M-sentences.txt")
pary_path = os.path.join(katalog_projektu, "data", "processed", "vo_pairs.txt")
czasowniki_path = os.path.join(katalog_projektu, "data", "processed", "vo_verbs.txt")
rzeczowniki_path = os.path.join(katalog_projektu, "data", "processed", "vo_nouns.txt")

ILE_CZASOWNIKOW = 100
ILE_RZECZOWNIKOW = 1000
# haver: "ha anos" to nie dopelnienie; participar: blad parsera (participar de)
WYKLUCZONE = {"haver", "participar"}

nlp = spacy.load("pt_core_news_md", disable=["ner"])

with open(input_path, "r", encoding="utf-8") as f:
    zdania = [linia.split("\t", 1)[1].strip() for linia in f if "\t" in linia]

pary = Counter()
for doc in nlp.pipe(zdania, batch_size=1000):
    for token in doc:
        if token.dep_ == "obj" and token.pos_ == "NOUN" and token.head.pos_ == "VERB":
            verbo = token.head.lemma_.lower()
            noun = token.lemma_.lower()
            if verbo.isalpha() and noun.isalpha() and verbo not in WYKLUCZONE:
                pary[(verbo, noun)] += 1

czasowniki = Counter()
for (verbo, _), ile in pary.items():
    czasowniki[verbo] += ile
wybrane_czasowniki = [v for v, _ in czasowniki.most_common(ILE_CZASOWNIKOW)]

rzeczowniki = Counter()
for (verbo, noun), ile in pary.items():
    if verbo in wybrane_czasowniki:
        rzeczowniki[noun] += ile
wybrane_rzeczowniki = rzeczowniki.most_common(ILE_RZECZOWNIKOW)

linie = []
linie.append("Pary czasownik + dopelnienie (VO)")
linie.append(f"Wystapienia par: {sum(pary.values())}")
linie.append(f"Rozne pary: {len(pary)}")
linie.append("")
linie.append(f"{'czasownik':<20}{'dopelnienie':<20}{'liczba':>8}")
linie.append("-" * 48)
for (verbo, noun), ile in pary.most_common():
    linie.append(f"{verbo:<20}{noun:<20}{ile:>8}")
with open(pary_path, "w", encoding="utf-8") as f:
    f.write("\n".join(linie) + "\n")

linie = []
linie.append(f"{ILE_CZASOWNIKOW} czasownikow przechodnich z najwieksza liczba dopelnien")
linie.append("")
linie.append(f"{'miejsce':>8}  {'czasownik':<20}{'dopelnienia':>12}")
linie.append("-" * 42)
for miejsce, verbo in enumerate(wybrane_czasowniki, start=1):
    linie.append(f"{miejsce:>8}  {verbo:<20}{czasowniki[verbo]:>12}")
with open(czasowniki_path, "w", encoding="utf-8") as f:
    f.write("\n".join(linie) + "\n")

linie = []
linie.append(f"{ILE_RZECZOWNIKOW} rzeczownikow najczesciej bedacych dopelnieniem tych czasownikow")
linie.append("")
linie.append(f"{'miejsce':>8}  {'rzeczownik':<20}{'wystapienia':>12}")
linie.append("-" * 42)
for miejsce, (noun, ile) in enumerate(wybrane_rzeczowniki, start=1):
    linie.append(f"{miejsce:>8}  {noun:<20}{ile:>12}")
with open(rzeczowniki_path, "w", encoding="utf-8") as f:
    f.write("\n".join(linie) + "\n")

print(f"Pary VO: {sum(pary.values())} wystapien, {len(pary)} roznych")
print(f"Czasownikow z dopelnieniem: {len(czasowniki)}, rzeczownikow jako dopelnienie: {len(rzeczowniki)}")
for prog in (1, 2, 3, 5):
    print(f"Rzeczowniki z co najmniej {prog} wystapieniami: {sum(1 for ile in rzeczowniki.values() if ile >= prog)}")
print(f"Zapisano: {pary_path}")
print(f"Zapisano: {czasowniki_path}")
print(f"Zapisano: {rzeczowniki_path}")
