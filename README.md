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
