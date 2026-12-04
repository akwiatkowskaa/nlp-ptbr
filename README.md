# NLP PT-BR Analysis

Portugalski brazylijski, teksty z Wikipedii. Korpus: **100 000** słów, **12 983** różnych wyrazów.

## Litery

Najczęstsze: `a` 12,61%, `e` 11,08%, `o` 10,45%, `s` 7,70%, `i` 7,38%.

## Prawo Zipfa

Nachylenie prostej log-log: **-1,030** (wzorzec -1). Prawo jest spełnione w przybliżeniu.

| ranga | wyraz | udział |
| ----: | ----- | -----: |
|     1 | de    |  6,14% |
|     2 | a     |  3,66% |
|     3 | e     |  3,53% |
|     4 | o     |  3,09% |
|     5 | do    |  2,67% |
|     6 | em    |  1,89% |
|     7 | da    |  1,78% |
|     8 | que   |  1,29% |

## 90% tekstu

Wystarczy znać **4 655** wyrazów (35,9% słownika). Lista zaczyna się od `de`, `a`, `e`, `o`, `do`.

## Rdzeń języka

100 wyrazów z największą liczbą sąsiadów. Graf: 12 982 węzłów, 56 954 krawędzi.

| miejsce | wyraz | sąsiedzi |
| ------: | ----- | -------: |
|       1 | de    |     1993 |
|       2 | e     |     1644 |
|       3 | a     |     1241 |
|       4 | o     |      870 |
|       5 | em    |      613 |
|       6 | que   |      579 |
|       7 | do    |      553 |
|       8 | da    |      549 |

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
