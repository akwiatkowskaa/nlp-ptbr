# NLP PT-BR Analysis

Portugalski brazylijski, teksty z Wikipedii i powieść *Dom Casmurro* (Machado de Assis). Korpus: **169 868** słów, **19 092** różnych wyrazów.

## Litery

Najczęstsze: `a` 12,80%, `e` 11,53%, `o` 10,34%, `s` 7,79%, `i` 6,96%.

## Prawo Zipfa

Nachylenie prostej log-log: **-1,066** (wzorzec -1). Prawo jest spełnione w przybliżeniu.

| ranga | wyraz | udział |
| ----: | ----- | -----: |
|     1 | de    |  4,87% |
|     2 | a     |  3,67% |
|     3 | e     |  3,44% |
|     4 | o     |  2,87% |
|     5 | que   |  2,36% |
|     6 | do    |  1,95% |
|     7 | da    |  1,45% |
|     8 | em    |  1,40% |

## 90% tekstu

Wystarczy znać **6 029** wyrazów (31,6% słownika). Lista zaczyna się od `de`, `a`, `e`, `o`, `que`.

## Rdzeń języka

100 wyrazów z największą liczbą sąsiadów. Graf: 19 092 węzłów, 97 304 krawędzi.

| miejsce | wyraz | sąsiedzi |
| ------: | ----- | -------: |
|       1 | de    |     2679 |
|       2 | e     |     2547 |
|       3 | a     |     1949 |
|       4 | o     |     1315 |
|       5 | que   |     1184 |
|       6 | em    |      768 |
|       7 | do    |      767 |
|       8 | da    |      750 |

Pełne tabele i wykresy: `data/processed/`.

## Zdania SVO - Genertor zdań prostych

100 rzeczowników, 100 czasowników (50 przechodnich, 30 nieprzechodnich, 20 zwrotnych), 100 przymiotników.

- Ela compra o pequeno livro. Ona kupuje małą książkę.
- Eu me levanto. Wstaję.
- Os livros foram comprados pelo grupo. Książki zostały kupione przez grupę.
- Você explicaria o problema? Wyjaśniłbyś ten problem?
- Compre o pequeno livro. Kup małą książkę.
- Não se levantem. Nie wstawajcie.

78 losowych zdań: `data/processed/svo_sentences.txt`.

Własne zdanie z terminala, z folderu `nlp-ptbr`: `python3 src/choose_svo.py`. Własny wybór składowych zdania.

## Sieć Kohonena - grupy znaczeniowe

**Dane.** Osobny, większy korpus: Leipzig, wiadomości pt-BR 2011, 1 mln zdań (169 tys. słów z części 1 to za mało). spaCy wyszukał pary czasownik + dopełnienie (VO), np. *tomar decisão* (podjąć decyzję). Wybrano 100 najczęstszych czasowników i 1000 rzeczowników. Pominięto *haver* (być, istnieć) i *participar* (uczestniczyć) - błędy parsera, np. w *há dois anos* (dwa lata temu) *anos* to nie dopełnienie.

**Metoda.** Każdy rzeczownik to wektor 100 liczb: ile razy wystąpił z każdym czasownikiem. Liczby są logarytmowane i ważone TF-IDF, czyli czasownik pasujący do prawie każdego rzeczownika (*ter* - mieć, *fazer* - robić, *dar* - dawać) dostaje niską wagę, bo nic nie mówi o znaczeniu. Bez tego dwie grupy z *ter* i *fazer* wchłaniały 60% słów. Sieć Kohonena ma 50 neuronów na siatce 5×10; podobne rzeczowniki trafiają do tego samego neuronu, podobne grupy leżą obok siebie.

**Wynik.** 28 grup, 22 neurony puste (granice między grupami).

| czasownik grupy | rzeczowniki |
| --------------- | ----------- |
| sofrer (doznać) | problema (problem), dor (ból), morte (śmierć), acidente (wypadek), crise (kryzys) |
| comprar (kupić) | produto (produkt), carro (samochód), roupa (ubranie), ônibus (autobus), passagem (bilet) |
| tomar (wziąć)   | decisão (decyzja), medida (środek), banho (kąpiel), café (kawa), lição (lekcja) |
| sentir (czuć)   | vontade (ochota), alegria (radość), saudade (tęsknota), culpa (wina), orgulho (duma) |
| pagar (płacić)  | preço (cena), taxa (opłata), imposto (podatek), custo (koszt), dívida (dług) |
| ler (czytać)    | história (historia), livro (książka), notícia (wiadomość), jornal (gazeta), carta (list) |
| disputar (walczyć o) | eleição (wybory), prêmio (nagroda), campeonato (mistrzostwa), competição (zawody), copa (puchar) |

Sieć, znając tylko czasowniki, tworzy logicznie uzasadnione, jednorodne pola znaczeniowe.

Błędy też mają sens: *gol* (bramka) trafił do nieszczęść, bo *sofrer gol* to „stracić bramkę”.

Wszystkie grupy: `data/processed/kohonen_clusters.txt`, mapa: `data/processed/kohonen.png`.

Korpus: [Leipzig Corpora Collection](https://wortschatz.uni-leipzig.de/en/download), `por-br_newscrawl_2011_1M`, rozpakować do `data/raw/leipzig/`