import os
import random

katalog_projektu = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
leksykon = os.path.join(katalog_projektu, "data", "lexicon")
output_path = os.path.join(katalog_projektu, "data", "processed", "svo_sentences.txt")

ZAIMKI = {
    "eu_m": ("eu", 0, "1", "s", "m"),
    "eu_f": ("eu", 0, "1", "s", "f"),
    "voce_m": ("você", 2, "3", "s", "m"),
    "voce_f": ("você", 2, "3", "s", "f"),
    "ele": ("ele", 2, "3", "s", "m"),
    "ela": ("ela", 2, "3", "s", "f"),
    "nos_m": ("nós", 3, "1", "p", "m"),
    "nos_f": ("nós", 3, "1", "p", "f"),
    "voces_m": ("vocês", 5, "3", "p", "m"),
    "voces_f": ("vocês", 5, "3", "p", "f"),
    "eles": ("eles", 5, "3", "p", "m"),
    "elas": ("elas", 5, "3", "p", "f"),
}

RODZAJNIKI = {
    "def": {("m", "s"): "o", ("f", "s"): "a", ("m", "p"): "os", ("f", "p"): "as"},
    "indef": {("m", "s"): "um", ("f", "s"): "uma", ("m", "p"): "uns", ("f", "p"): "umas"},
    "meu": {("m", "s"): "meu", ("f", "s"): "minha", ("m", "p"): "meus", ("f", "p"): "minhas"},
    "nosso": {("m", "s"): "nosso", ("f", "s"): "nossa", ("m", "p"): "nossos", ("f", "p"): "nossas"},
    "este": {("m", "s"): "este", ("f", "s"): "esta", ("m", "p"): "estes", ("f", "p"): "estas"},
    "esse": {("m", "s"): "esse", ("f", "s"): "essa", ("m", "p"): "esses", ("f", "p"): "essas"},
    "aquele": {("m", "s"): "aquele", ("f", "s"): "aquela", ("m", "p"): "aqueles", ("f", "p"): "aquelas"},
    "outro": {("m", "s"): "outro", ("f", "s"): "outra", ("m", "p"): "outros", ("f", "p"): "outras"},
    "algum": {("m", "s"): "algum", ("f", "s"): "alguma", ("m", "p"): "alguns", ("f", "p"): "algumas"},
}

WYJATKI = {
    "bom": {("m", "s"): "bom", ("f", "s"): "boa", ("m", "p"): "bons", ("f", "p"): "boas"},
    "mau": {("m", "s"): "mau", ("f", "s"): "má", ("m", "p"): "maus", ("f", "p"): "más"},
}

SER = {
    "presente": ["sou", "é", "é", "somos", "são", "são"],
    "imperfeito": ["era", "era", "era", "éramos", "eram", "eram"],
    "perfeito": ["fui", "foi", "foi", "fomos", "foram", "foram"],
    "mqp": ["fora", "fora", "fora", "fôramos", "foram", "foram"],
    "futuro": ["serei", "será", "será", "seremos", "serão", "serão"],
    "condicional": ["seria", "seria", "seria", "seríamos", "seriam", "seriam"],
    "imperativo": ["", "seja", "seja", "sejamos", "sejam", "sejam"],
}

TER = {
    "presente": ["tenho", "tem", "tem", "temos", "têm", "têm"],
    "imperfeito": ["tinha", "tinha", "tinha", "tínhamos", "tinham", "tinham"],
    "perfeito": ["tive", "teve", "teve", "tivemos", "tiveram", "tiveram"],
    "mqp": ["tivera", "tivera", "tivera", "tivéramos", "tiveram", "tiveram"],
    "futuro": ["terei", "terá", "terá", "teremos", "terão", "terão"],
    "condicional": ["teria", "teria", "teria", "teríamos", "teriam", "teriam"],
    "imperativo": ["", "tenha", "tenha", "tenhamos", "tenham", "tenham"],
}

KONCOWKI = {
    "presente": {
        "ar": ["o", "a", "a", "amos", "am", "am"],
        "er": ["o", "e", "e", "emos", "em", "em"],
        "ir": ["o", "e", "e", "imos", "em", "em"],
    },
    "imperfeito": {
        "ar": ["ava", "ava", "ava", "ávamos", "avam", "avam"],
        "er": ["ia", "ia", "ia", "íamos", "iam", "iam"],
        "ir": ["ia", "ia", "ia", "íamos", "iam", "iam"],
    },
    "perfeito": {
        "ar": ["ei", "ou", "ou", "amos", "aram", "aram"],
        "er": ["i", "eu", "eu", "emos", "eram", "eram"],
        "ir": ["i", "iu", "iu", "imos", "iram", "iram"],
    },
    "mqp": {
        "ar": ["ara", "ara", "ara", "áramos", "aram", "aram"],
        "er": ["era", "era", "era", "êramos", "eram", "eram"],
        "ir": ["ira", "ira", "ira", "íramos", "iram", "iram"],
    },
    "imperativo": {
        "ar": ["", "e", "e", "emos", "em", "em"],
        "er": ["", "a", "a", "amos", "am", "am"],
        "ir": ["", "a", "a", "amos", "am", "am"],
    },
}

BEZOKOLICZNIK = {
    "futuro": ["ei", "á", "á", "emos", "ão", "ão"],
    "condicional": ["ia", "ia", "ia", "íamos", "iam", "iam"],
}

# czas zlozony: w jakim czasie stoi "ter"
ZLOZONE = {
    "perfeito_composto": "presente",
    "mqp_composto": "imperfeito",
    "futuro_composto": "futuro",
    "condicional_composto": "condicional",
}

NAZWA_CZASU = {
    "presente": "presente",
    "imperfeito": "pretérito imperfeito",
    "perfeito": "pretérito perfeito",
    "mqp": "mais-que-perfeito",
    "futuro": "futuro do presente",
    "perfeito_composto": "pretérito perfeito composto",
    "mqp_composto": "mais-que-perfeito composto",
    "futuro_composto": "futuro composto",
    "condicional": "futuro do pretérito",
    "condicional_composto": "futuro do pretérito composto",
    "imperativo": "imperativo",
}


def wczytaj(nazwa):
    sciezka = os.path.join(leksykon, nazwa)
    wiersze = []
    with open(sciezka, encoding="utf-8") as plik:
        for linia in plik:
            linia = linia.split("#", 1)[0].strip()
            if linia:
                wiersze.append(linia.split())
    return wiersze


WYJATKI_LM = {"sol": "sóis", "hotel": "hotéis"}


def liczba_mnoga(slowo):
    if slowo in WYJATKI_LM:
        return WYJATKI_LM[slowo]
    if slowo.endswith("m"):
        return slowo[:-1] + "ns"
    if slowo.endswith("l"):
        return slowo[:-1] + "is"
    if slowo.endswith(("r", "z")):
        return slowo + "es"
    if slowo.endswith("s"):
        return slowo
    return slowo + "s"


def uzgodnij(slowo, gen, num):
    if slowo in WYJATKI:
        return WYJATKI[slowo][(gen, num)]
    forma = slowo[:-1] + ("a" if gen == "f" else "o") if slowo.endswith("o") else slowo
    if num == "p":
        forma = liczba_mnoga(forma)
    return forma


def polacz(infinitivo, koncowka):
    temat = infinitivo[:-2]
    pierwsza = koncowka[0]
    if infinitivo.endswith("car") and pierwsza in "ei":
        temat = temat[:-1] + "qu"
    elif infinitivo.endswith("gar") and pierwsza in "ei":
        temat = temat[:-1] + "gu"
    elif infinitivo.endswith("çar") and pierwsza in "ei":
        temat = temat[:-1] + "c"
    elif infinitivo.endswith(("cer", "cir")) and pierwsza in "oa":
        temat = temat[:-1] + "ç"
    elif infinitivo.endswith(("ger", "gir")) and pierwsza in "oa":
        temat = temat[:-1] + "j"
    return temat + koncowka


def conjugar(infinitivo, czas, idx):
    if infinitivo == "ser":
        return SER[czas][idx]
    if infinitivo == "ter":
        return TER[czas][idx]
    if czas in BEZOKOLICZNIK:
        return infinitivo + BEZOKOLICZNIK[czas][idx]
    koncowka = KONCOWKI[czas][infinitivo[-2:]][idx]
    if koncowka == "":
        return ""
    return polacz(infinitivo, koncowka)


def imieslow(infinitivo):
    temat = infinitivo[:-2]
    if infinitivo.endswith("ar"):
        return temat + "ado"
    return temat + "ido"


def forma_orzeczenia(infinitivo, czas, idx, strona, gen, num):
    part = imieslow(infinitivo)
    if strona == "bierna":
        zgodny = uzgodnij(part, gen, num)
        if czas in ZLOZONE:
            return [conjugar("ter", ZLOZONE[czas], idx), "sido", zgodny]
        return [conjugar("ser", czas, idx), zgodny]
    if czas in ZLOZONE:
        return [conjugar("ter", ZLOZONE[czas], idx), part]
    return [conjugar(infinitivo, czas, idx)]


def fraza(rzeczowniki, spec):
    _, noun, num, det, adj = spec
    gen = rzeczowniki[noun]
    czesci = []
    if det:
        czesci.append(RODZAJNIKI[det][(gen, num)])
    if adj:
        czesci.append(uzgodnij(adj, gen, num))
    czesci.append(liczba_mnoga(noun) if num == "p" else noun)
    return " ".join(czesci), gen, num


def meta(rzeczowniki, spec):
    if spec[0] == "z":
        forma, idx, pessoa, num, gen = ZAIMKI[spec[1]]
        return {"tekst": forma, "idx": idx, "pessoa": pessoa, "num": num, "gen": gen}
    tekst, gen, num = fraza(rzeczowniki, spec)
    return {
        "tekst": tekst,
        "idx": 2 if num == "s" else 5,
        "pessoa": "3",
        "num": num,
        "gen": gen,
    }


def z_por(rzeczowniki, spec):
    if spec[0] == "z":
        forma = ZAIMKI[spec[1]][0]
        if forma == "eu":
            return "por mim"
        return "por " + forma
    tekst = meta(rzeczowniki, spec)["tekst"]
    for przed, po in (("os ", "pelos "), ("as ", "pelas "), ("o ", "pelo "), ("a ", "pela ")):
        if tekst.startswith(przed):
            return po + tekst[len(przed):]
    return "por " + tekst


def clitico(pessoa, num, gen):
    if pessoa == "1" and num == "s":
        return "me"
    if pessoa == "1" and num == "p":
        return "nos"
    if num == "s":
        return "o" if gen == "m" else "a"
    return "os" if gen == "m" else "as"


def enkliza(verbo, clit):
    if clit in ("o", "a", "os", "as") and verbo.endswith("m"):
        clit = {"o": "no", "a": "na", "os": "nos", "as": "nas"}[clit]
    return f"{verbo}-{clit}"


def wplec(slowa, clit, przeczenie, z_myslnikiem):
    if not clit:
        return slowa
    if z_myslnikiem:
        return [enkliza(slowa[0], clit)] + slowa[1:]
    if przeczenie or len(slowa) == 1:
        return [clit] + slowa
    return [slowa[0], clit] + slowa[1:]


def zakoncz(tekst, pytanie):
    return tekst[0].upper() + tekst[1:] + ("?" if pytanie else ".")


def zbuduj(rzeczowniki, czas, verbo, podmiot, dopelnienie=None, agens=None,
           przeczenie=False, pytanie=False, strona="czynna",
           imperatyw=False, zwrotny=False):
    kto = meta(rzeczowniki, podmiot)
    czas_formy = "imperativo" if imperatyw else czas
    slowa = forma_orzeczenia(verbo, czas_formy, kto["idx"], strona, kto["gen"], kto["num"])

    if strona == "bierna":
        czesci = []
        if not imperatyw:
            czesci.append(kto["tekst"])
        if przeczenie:
            czesci.append("não")
        czesci += slowa
        if imperatyw:
            czesci.append(kto["tekst"])
        if agens:
            czesci.append(z_por(rzeczowniki, agens))
        return zakoncz(" ".join(czesci), pytanie and not imperatyw)

    clit = None
    dopelnienie_tekst = None
    if zwrotny:
        clit = clitico(kto["pessoa"], kto["num"], kto["gen"])
        if clit not in ("me", "nos"):
            clit = "se"
    elif dopelnienie is not None:
        if dopelnienie[0] == "z" and ZAIMKI[dopelnienie[1]][0] in ("você", "vocês"):
            dopelnienie_tekst = ZAIMKI[dopelnienie[1]][0]
        elif dopelnienie[0] == "z":
            _, _, pessoa, num, gen = ZAIMKI[dopelnienie[1]]
            clit = clitico(pessoa, num, gen)
        else:
            dopelnienie_tekst = meta(rzeczowniki, dopelnienie)["tekst"]

    slowa = wplec(slowa, clit, przeczenie, imperatyw and not przeczenie)
    czesci = []
    if not imperatyw:
        czesci.append(kto["tekst"])
    if przeczenie:
        czesci.append("não")
    czesci += slowa
    if dopelnienie_tekst:
        czesci.append(dopelnienie_tekst)
    return zakoncz(" ".join(czesci), pytanie and not imperatyw)


def sprawdz_odmiane():
    pary = [
        ("falar", "presente", 0, "falo"),
        ("falar", "presente", 3, "falamos"),
        ("falar", "imperfeito", 3, "falávamos"),
        ("falar", "perfeito", 0, "falei"),
        ("falar", "perfeito", 2, "falou"),
        ("falar", "mqp", 3, "faláramos"),
        ("falar", "futuro", 0, "falarei"),
        ("falar", "futuro", 2, "falará"),
        ("falar", "futuro", 5, "falarão"),
        ("falar", "condicional", 3, "falaríamos"),
        ("falar", "imperativo", 2, "fale"),
        ("falar", "imperativo", 5, "falem"),
        ("comer", "presente", 0, "como"),
        ("comer", "perfeito", 2, "comeu"),
        ("comer", "imperativo", 2, "coma"),
        ("partir", "presente", 3, "partimos"),
        ("partir", "perfeito", 2, "partiu"),
        ("partir", "imperativo", 2, "parta"),
        ("chegar", "perfeito", 0, "cheguei"),
        ("chegar", "perfeito", 2, "chegou"),
        ("chegar", "imperativo", 2, "chegue"),
        ("ficar", "perfeito", 0, "fiquei"),
        ("ficar", "imperativo", 2, "fique"),
        ("começar", "presente", 0, "começo"),
        ("começar", "imperativo", 2, "comece"),
        ("começar", "perfeito", 0, "comecei"),
        ("pagar", "imperativo", 2, "pague"),
        ("explicar", "imperativo", 2, "explique"),
        ("crescer", "presente", 0, "cresço"),
        ("crescer", "imperativo", 2, "cresça"),
        ("crescer", "perfeito", 0, "cresci"),
        ("corrigir", "presente", 0, "corrijo"),
        ("corrigir", "presente", 5, "corrigem"),
        ("corrigir", "imperativo", 2, "corrija"),
        ("ser", "presente", 0, "sou"),
        ("ser", "presente", 2, "é"),
        ("ser", "presente", 5, "são"),
        ("ser", "perfeito", 2, "foi"),
        ("ser", "mqp", 2, "fora"),
        ("ser", "futuro", 2, "será"),
        ("ser", "condicional", 2, "seria"),
        ("ser", "imperativo", 2, "seja"),
        ("ser", "imperativo", 5, "sejam"),
        ("ter", "presente", 2, "tem"),
        ("ter", "presente", 5, "têm"),
        ("ter", "imperfeito", 3, "tínhamos"),
        ("ter", "futuro", 2, "terá"),
        ("ter", "condicional", 5, "teriam"),
    ]
    for inf, czas, idx, oczekiwane in pary:
        otrzymane = conjugar(inf, czas, idx)
        if otrzymane != oczekiwane:
            raise SystemExit(f"odmiana {inf} {czas}: {otrzymane} != {oczekiwane}")
    if uzgodnij("comprado", "f", "p") != "compradas":
        raise SystemExit("zgodnosc imieslowu")
    if uzgodnij("bom", "f", "s") != "boa" or uzgodnij("mau", "f", "p") != "más":
        raise SystemExit("bom/mau")
    if uzgodnij("azul", "m", "p") != "azuis" or uzgodnij("feliz", "f", "p") != "felizes":
        raise SystemExit("przymiotnik")
    for slowo, oczekiwane in (("homem", "homens"), ("flor", "flores"), ("viagem", "viagens"), ("rapaz", "rapazes"), ("sol", "sóis"), ("hotel", "hotéis")):
        if liczba_mnoga(slowo) != oczekiwane:
            raise SystemExit(f"lm {slowo}")


def losowa_fraza(rng, rzeczowniki, przymiotniki, z_rodzajnikiem=None):
    noun = rng.choice(list(rzeczowniki))
    num = rng.choice(["s", "p"])
    if z_rodzajnikiem is None:
        det = rng.choice(["", "def", "indef", "meu", "nosso", "este", "esse", "aquele", "outro", "algum"])
    else:
        det = z_rodzajnikiem
    adj = rng.choice(przymiotniki) if rng.random() < 0.5 else None
    return ("f", noun, num, det, adj)


def losowe_zdanie(rng, rzeczowniki, czasowniki, przymiotniki):
    imperatyw = rng.random() < 0.18
    czasy = [
        "presente", "imperfeito", "perfeito", "mqp", "futuro", "condicional",
        "perfeito_composto", "mqp_composto", "futuro_composto", "condicional_composto",
    ]
    czas = rng.choice(czasy)
    verbo, typ = rng.choice(czasowniki)
    strona = "bierna" if typ == "vt" and rng.random() < 0.3 else "czynna"
    przeczenie = rng.random() < 0.35
    pytanie = (not imperatyw) and rng.random() < 0.3
    if imperatyw and strona == "czynna":
        podmiot = ("z", rng.choice(["voce_m", "voces_m"]))
    elif strona == "bierna" or rng.random() < 0.55:
        podmiot = losowa_fraza(rng, rzeczowniki, przymiotniki)
    else:
        podmiot = ("z", rng.choice(list(ZAIMKI)))
    dopelnienie = None
    if typ == "vt" and strona == "czynna":
        if rng.random() < 0.45:
            dopelnienie = ("z", rng.choice(["eu_m", "ele", "ela", "nos_m", "eles", "elas", "voce_f"]))
        else:
            dopelnienie = losowa_fraza(rng, rzeczowniki, przymiotniki)
    agens = losowa_fraza(rng, rzeczowniki, przymiotniki, "def") if strona == "bierna" else None
    return zbuduj(
        rzeczowniki, czas, verbo, podmiot, dopelnienie, agens,
        przeczenie=przeczenie, pytanie=pytanie, strona=strona,
        imperatyw=imperatyw, zwrotny=(typ == "vr"),
    )


def main():
    rzeczowniki = {forma: gen for forma, gen in wczytaj("nouns.txt")}
    czasowniki = [(forma, typ) for forma, typ in wczytaj("verbs.txt")]
    przymiotniki = [wiersz[0] for wiersz in wczytaj("adjectives.txt")]
    if len(rzeczowniki) < 100 or len(czasowniki) < 100 or len(przymiotniki) < 100:
        raise SystemExit("leksykon ma mniej niz 100 wyrazow w ktorejs liscie")
    typy = {}
    for forma, typ in czasowniki:
        typy[typ] = typy.get(typ, 0) + 1
        if not forma.endswith(("ar", "er", "ir")) or typ not in ("vt", "vi", "vr"):
            raise SystemExit(f"zly czasownik: {forma} {typ}")
    sprawdz_odmiane()

    R = rzeczowniki
    Z = lambda klucz: ("z", klucz)
    F = lambda noun, num="s", det="def", adj=None: ("f", noun, num, det, adj)

    def zdanie(**kwargs):
        return zbuduj(R, **kwargs)

    bloki = [
        ("Fraza rzeczownikowa i zaimki", [
            ("rodzajnik określony + przymiotnik", zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro", adj="pequeno"))),
            ("dwie frazy bez przymiotnika", zdanie(czas="presente", verbo="chamar", podmiot=F("amigo"), dopelnienie=F("menina"))),
            ("sam rzeczownik", zdanie(czas="presente", verbo="chegar", podmiot=F("aluno", det=""))),
            ("przymiotnik bez rodzajnika", zdanie(czas="presente", verbo="chorar", podmiot=F("menino", det="", adj="pequeno"))),
            ("rodzajnik nieokreślony", zdanie(czas="presente", verbo="usar", podmiot=Z("nos_m"), dopelnienie=F("carro", det="indef", adj="novo"))),
            ("zaimek dzierżawczy", zdanie(czas="presente", verbo="chegar", podmiot=F("filho", det="meu", adj="pequeno"))),
            ("zaimek dzierżawczy nosso", zdanie(czas="presente", verbo="descansar", podmiot=F("família", det="nosso"))),
            ("zaimek wskazujący este", zdanie(czas="presente", verbo="existir", podmiot=F("escola", det="este", adj="novo"))),
            ("zaimek wskazujący esse", zdanie(czas="presente", verbo="correr", podmiot=F("grupo", det="esse"))),
            ("zaimek wskazujący aquele", zdanie(czas="presente", verbo="voltar", podmiot=F("grupo", det="aquele"))),
            ("zaimek outro", zdanie(czas="presente", verbo="entrar", podmiot=F("aluno", det="outro"))),
            ("zaimek algum", zdanie(czas="presente", verbo="aparecer", podmiot=F("pergunta", det="algum"))),
            ("liczba mnoga", zdanie(czas="presente", verbo="chegar", podmiot=F("aluno", "p", "indef", "novo"))),
            ("liczba mnoga + rodzajnik określony", zdanie(czas="presente", verbo="existir", podmiot=F("cidade", "p", "def", "grande"))),
            ("zaimek jako dopełnienie", zdanie(czas="presente", verbo="chamar", podmiot=Z("ela"), dopelnienie=Z("eu_m"))),
            ("zaimek você jako dopełnienie", zdanie(czas="presente", verbo="chamar", podmiot=Z("ela"), dopelnienie=Z("voce_m"))),
            ("zaimek dopełnienia w 3. os.", zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=Z("ele"))),
            ("zaimek nas jako dopełnienie", zdanie(czas="presente", verbo="ajudar", podmiot=F("professor"), dopelnienie=Z("nos_m"))),
        ]),
        ("Typ czasownika", [
            ("nieprzechodni", zdanie(czas="presente", verbo="chegar", podmiot=F("menino"))),
            ("nieprzechodni, pretérito perfeito", zdanie(czas="perfeito", verbo="chegar", podmiot=F("menino"))),
            ("nieprzechodni, przeczenie", zdanie(czas="presente", verbo="chorar", podmiot=F("menina"), przeczenie=True)),
            ("zwrotny", zdanie(czas="presente", verbo="levantar", podmiot=Z("eu_m"), zwrotny=True)),
            ("zwrotny, pretérito perfeito", zdanie(czas="perfeito", verbo="levantar", podmiot=Z("eu_m"), zwrotny=True)),
            ("zwrotny, tryb przypuszczający", zdanie(czas="condicional", verbo="sentar", podmiot=Z("nos_m"), zwrotny=True)),
            ("zwrotny, czas złożony", zdanie(czas="mqp_composto", verbo="levantar", podmiot=Z("eles"), zwrotny=True)),
            ("zwrotny, przeczenie", zdanie(czas="presente", verbo="sentar", podmiot=Z("voces_m"), przeczenie=True, zwrotny=True)),
            ("przechodni", zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro", adj="pequeno"))),
        ]),
        ("Czasy oznajmujące i tryb przypuszczający", [
            ("presente", zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro"))),
            ("pretérito imperfeito", zdanie(czas="imperfeito", verbo="comprar", podmiot=Z("nos_m"), dopelnienie=F("carro", det="indef"))),
            ("pretérito perfeito", zdanie(czas="perfeito", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro"))),
            ("mais-que-perfeito", zdanie(czas="mqp", verbo="comprar", podmiot=Z("ele"), dopelnienie=F("quadro"))),
            ("futuro do presente", zdanie(czas="futuro", verbo="comprar", podmiot=Z("eu_m"), dopelnienie=F("livro"))),
            ("pretérito perfeito composto", zdanie(czas="perfeito_composto", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("quadro"))),
            ("mais-que-perfeito composto", zdanie(czas="mqp_composto", verbo="vender", podmiot=Z("nos_m"), dopelnienie=F("carro"))),
            ("futuro composto", zdanie(czas="futuro_composto", verbo="encontrar", podmiot=Z("eu_m"), dopelnienie=F("amigo"))),
            ("futuro do pretérito", zdanie(czas="condicional", verbo="explicar", podmiot=Z("voce_m"), dopelnienie=F("problema"), pytanie=True)),
            ("futuro do pretérito composto", zdanie(czas="condicional_composto", verbo="explicar", podmiot=Z("voce_m"), dopelnienie=F("problema"), pytanie=True)),
            ("futuro do pretérito, 3. os. lm", zdanie(czas="condicional_composto", verbo="guardar", podmiot=Z("eles"), dopelnienie=F("mapa"))),
        ]),
        ("Pytanie i przeczenie", [
            ("przeczenie", zdanie(czas="presente", verbo="usar", podmiot=Z("nos_m"), dopelnienie=F("carro", det="indef", adj="novo"), przeczenie=True)),
            ("pytanie", zdanie(czas="presente", verbo="visitar", podmiot=Z("voce_m"), dopelnienie=F("museu"), pytanie=True)),
            ("przeczenie i pytanie", zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro"), przeczenie=True, pytanie=True)),
            ("przeczenie + zaimek", zdanie(czas="presente", verbo="visitar", podmiot=Z("eles"), dopelnienie=Z("elas"), przeczenie=True)),
            ("przeczenie + czas złożony", zdanie(czas="perfeito_composto", verbo="chamar", podmiot=Z("ela"), dopelnienie=Z("eu_m"), przeczenie=True)),
        ]),
        ("Strona bierna", [
            ("presente", zdanie(czas="presente", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("pretérito imperfeito", zdanie(czas="imperfeito", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("pretérito perfeito", zdanie(czas="perfeito", verbo="comprar", podmiot=F("livro", "p"), strona="bierna", agens=F("grupo"))),
            ("mais-que-perfeito", zdanie(czas="mqp", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("futuro do presente", zdanie(czas="futuro", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("futuro do pretérito", zdanie(czas="condicional", verbo="visitar", podmiot=F("casa", adj="novo"), strona="bierna", agens=F("professora"))),
            ("pretérito perfeito composto", zdanie(czas="perfeito_composto", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("mais-que-perfeito composto", zdanie(czas="mqp_composto", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("futuro composto", zdanie(czas="futuro_composto", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("futuro do pretérito composto", zdanie(czas="condicional_composto", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"))),
            ("zaimek jako pacjent", zdanie(czas="presente", verbo="chamar", podmiot=Z("eu_f"), strona="bierna", agens=Z("ele"))),
            ("1. os. lm", zdanie(czas="presente", verbo="chamar", podmiot=Z("nos_m"), strona="bierna", agens=F("professor"))),
        ]),
        ("Tryb rozkazujący", [
            ("twierdzący, dopełnienie", zdanie(czas="imperativo", verbo="comprar", podmiot=Z("voce_m"), dopelnienie=F("livro", adj="pequeno"), imperatyw=True)),
            ("przeczący", zdanie(czas="imperativo", verbo="comprar", podmiot=Z("voce_m"), dopelnienie=F("livro"), przeczenie=True, imperatyw=True)),
            ("zaimek, ênclise", zdanie(czas="imperativo", verbo="chamar", podmiot=Z("voce_m"), dopelnienie=Z("ele"), imperatyw=True)),
            ("zaimek, przeczenie", zdanie(czas="imperativo", verbo="chamar", podmiot=Z("voce_m"), dopelnienie=Z("ele"), przeczenie=True, imperatyw=True)),
            ("liczba mnoga + zaimek", zdanie(czas="imperativo", verbo="chamar", podmiot=Z("voces_m"), dopelnienie=Z("ele"), imperatyw=True)),
            ("nieprzechodni", zdanie(czas="imperativo", verbo="chegar", podmiot=Z("voce_m"), imperatyw=True)),
            ("nieprzechodni, liczba mnoga, przeczenie", zdanie(czas="imperativo", verbo="chegar", podmiot=Z("voces_m"), przeczenie=True, imperatyw=True)),
            ("zwrotny", zdanie(czas="imperativo", verbo="levantar", podmiot=Z("voce_m"), imperatyw=True, zwrotny=True)),
            ("zwrotny, przeczenie, liczba mnoga", zdanie(czas="imperativo", verbo="levantar", podmiot=Z("voces_m"), przeczenie=True, imperatyw=True, zwrotny=True)),
            ("strona bierna", zdanie(czas="imperativo", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"), imperatyw=True)),
            ("strona bierna, przeczenie", zdanie(czas="imperativo", verbo="comprar", podmiot=F("livro", "p"), strona="bierna", agens=F("grupo"), przeczenie=True, imperatyw=True)),
        ]),
    ]

    oczekiwane = {
        "Ela compra o pequeno livro.": zdanie(czas="presente", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("livro", adj="pequeno")),
        "Eu me levanto.": zdanie(czas="presente", verbo="levantar", podmiot=Z("eu_m"), zwrotny=True),
        "A casa é comprada pelo amigo.": zdanie(czas="presente", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo")),
        "Os livros foram comprados pelo grupo.": zdanie(czas="perfeito", verbo="comprar", podmiot=F("livro", "p"), strona="bierna", agens=F("grupo")),
        "A nova casa seria visitada pela professora.": zdanie(czas="condicional", verbo="visitar", podmiot=F("casa", adj="novo"), strona="bierna", agens=F("professora")),
        "Você explicaria o problema?": zdanie(czas="condicional", verbo="explicar", podmiot=Z("voce_m"), dopelnienie=F("problema"), pytanie=True),
        "Ela tem comprado o quadro.": zdanie(czas="perfeito_composto", verbo="comprar", podmiot=Z("ela"), dopelnienie=F("quadro")),
        "Ela não me tem chamado.": zdanie(czas="perfeito_composto", verbo="chamar", podmiot=Z("ela"), dopelnienie=Z("eu_m"), przeczenie=True),
        "Eles tinham se levantado.": zdanie(czas="mqp_composto", verbo="levantar", podmiot=Z("eles"), zwrotny=True),
        "Compre o pequeno livro.": zdanie(czas="imperativo", verbo="comprar", podmiot=Z("voce_m"), dopelnienie=F("livro", adj="pequeno"), imperatyw=True),
        "Não o chame.": zdanie(czas="imperativo", verbo="chamar", podmiot=Z("voce_m"), dopelnienie=Z("ele"), przeczenie=True, imperatyw=True),
        "Chamem-no.": zdanie(czas="imperativo", verbo="chamar", podmiot=Z("voces_m"), dopelnienie=Z("ele"), imperatyw=True),
        "Levante-se.": zdanie(czas="imperativo", verbo="levantar", podmiot=Z("voce_m"), imperatyw=True, zwrotny=True),
        "Não se levantem.": zdanie(czas="imperativo", verbo="levantar", podmiot=Z("voces_m"), przeczenie=True, imperatyw=True, zwrotny=True),
        "Seja comprada a casa pelo amigo.": zdanie(czas="imperativo", verbo="comprar", podmiot=F("casa"), strona="bierna", agens=F("amigo"), imperatyw=True),
        "Eu sou chamada por ele.": zdanie(czas="presente", verbo="chamar", podmiot=Z("eu_f"), strona="bierna", agens=Z("ele")),
    }
    for oczekiwane_zdanie, otrzymane in oczekiwane.items():
        if otrzymane != oczekiwane_zdanie:
            raise SystemExit(f"zdanie:\n  {otrzymane}\n  != {oczekiwane_zdanie}")

    rng = random.Random(14)
    losowe = []
    while len(losowe) < 12:
        t = losowe_zdanie(rng, rzeczowniki, czasowniki, przymiotniki)
        if "  " in t or "None" in t:
            raise SystemExit(f"zle zdanie: {t}")
        losowe.append(t)
    bloki.append(("Przykłady losowe", [(f"losowe {i}", t) for i, t in enumerate(losowe, 1)]))

    linie = [
        "Generator SVO, portugalski brazylijski",
        f"Rzeczowniki: {len(rzeczowniki)}",
        f"Czasowniki: {len(czasowniki)} (przechodnie {typy['vt']}, nieprzechodnie {typy['vi']}, zwrotne {typy['vr']})",
        f"Przymiotniki: {len(przymiotniki)}",
        "Podmiot i dopełnienie: fraza rzeczownikowa albo zaimek osobowy.",
        "Fraza: rzeczownik, opcjonalnie przymiotnik przed nim i rodzajnik albo zaimek.",
        "Czasy oznajmujące i złożone, tryb przypuszczający, rozkazujący, pytanie, przeczenie, strona czynna i bierna.",
        "",
    ]
    liczba_zdan = 0
    for nazwa, pary in bloki:
        linie.append(nazwa)
        linie.append("-" * len(nazwa))
        for opis, t in pary:
            linie.append(f"[{opis}]")
            linie.append(t)
            liczba_zdan += 1
        linie.append("")

    tekst = "\n".join(linie).rstrip() + "\n"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as plik:
        plik.write(tekst)

    print(tekst)
    print(f"Zdania: {liczba_zdan}")
    print(f"Zapisano: {output_path}")


if __name__ == "__main__":
    main()
