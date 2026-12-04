# Polskie znaczenia i prosta odmiana do tłumaczenia zdania.
# Rzeczownik: mianownik, mianownik lm, biernik, biernik lm, dopełniacz, dopełniacz lm, rodzaj.
# Rodzaj: f, m (nieżywotny), n, mp (męskoosobowy).

RZECZ = {
    "livro": ("książka", "książki", "książkę", "książki", "książki", "książek", "f"),
    "caderno": ("zeszyt", "zeszyty", "zeszyt", "zeszyty", "zeszytu", "zeszytów", "m"),
    "texto": ("tekst", "teksty", "tekst", "teksty", "tekstu", "tekstów", "m"),
    "jornal": ("gazeta", "gazety", "gazetę", "gazety", "gazety", "gazet", "f"),
    "mapa": ("mapa", "mapy", "mapę", "mapy", "mapy", "map", "f"),
    "quadro": ("obraz", "obrazy", "obraz", "obrazy", "obrazu", "obrazów", "m"),
    "filme": ("film", "filmy", "film", "filmy", "filmu", "filmów", "m"),
    "carro": ("samochód", "samochody", "samochód", "samochody", "samochodu", "samochodów", "m"),
    "trem": ("pociąg", "pociągi", "pociąg", "pociągi", "pociągu", "pociągów", "m"),
    "barco": ("statek", "statki", "statek", "statki", "statku", "statków", "m"),
    "caminho": ("droga", "drogi", "drogę", "drogi", "drogi", "dróg", "f"),
    "mercado": ("rynek", "rynki", "rynek", "rynki", "rynku", "rynków", "m"),
    "parque": ("park", "parki", "park", "parki", "parku", "parków", "m"),
    "jardim": ("ogród", "ogrody", "ogród", "ogrody", "ogrodu", "ogrodów", "m"),
    "quarto": ("pokój", "pokoje", "pokój", "pokoje", "pokoju", "pokoi", "m"),
    "banheiro": ("łazienka", "łazienki", "łazienkę", "łazienki", "łazienki", "łazienek", "f"),
    "escritório": ("biuro", "biura", "biuro", "biura", "biura", "biur", "n"),
    "prédio": ("budynek", "budynki", "budynek", "budynki", "budynku", "budynków", "m"),
    "apartamento": ("mieszkanie", "mieszkania", "mieszkanie", "mieszkania", "mieszkania", "mieszkań", "n"),
    "hotel": ("hotel", "hotele", "hotel", "hotele", "hotelu", "hoteli", "m"),
    "restaurante": ("restauracja", "restauracje", "restaurację", "restauracje", "restauracji", "restauracji", "f"),
    "museu": ("muzeum", "muzea", "muzeum", "muzea", "muzeum", "muzeów", "n"),
    "teatro": ("teatr", "teatry", "teatr", "teatry", "teatru", "teatrów", "m"),
    "estádio": ("stadion", "stadiony", "stadion", "stadiony", "stadionu", "stadionów", "m"),
    "jogo": ("mecz", "mecze", "mecz", "mecze", "meczu", "meczów", "m"),
    "aluno": ("uczeń", "uczniowie", "ucznia", "uczniów", "ucznia", "uczniów", "mp"),
    "professor": ("nauczyciel", "nauczyciele", "nauczyciela", "nauczycieli", "nauczyciela", "nauczycieli", "mp"),
    "médico": ("lekarz", "lekarze", "lekarza", "lekarzy", "lekarza", "lekarzy", "mp"),
    "amigo": ("przyjaciel", "przyjaciele", "przyjaciela", "przyjaciół", "przyjaciela", "przyjaciół", "mp"),
    "menino": ("chłopiec", "chłopcy", "chłopca", "chłopców", "chłopca", "chłopców", "mp"),
    "filho": ("syn", "synowie", "syna", "synów", "syna", "synów", "mp"),
    "pai": ("ojciec", "ojcowie", "ojca", "ojców", "ojca", "ojców", "mp"),
    "homem": ("mężczyzna", "mężczyźni", "mężczyznę", "mężczyzn", "mężczyzny", "mężczyzn", "mp"),
    "rapaz": ("chłopak", "chłopaki", "chłopaka", "chłopaków", "chłopaka", "chłopaków", "mp"),
    "rio": ("rzeka", "rzeki", "rzekę", "rzeki", "rzeki", "rzek", "f"),
    "mar": ("morze", "morza", "morze", "morza", "morza", "mórz", "n"),
    "lago": ("jezioro", "jeziora", "jezioro", "jeziora", "jeziora", "jezior", "n"),
    "campo": ("pole", "pola", "pole", "pola", "pola", "pól", "n"),
    "sol": ("słońce", "słońca", "słońce", "słońca", "słońca", "słońc", "n"),
    "vento": ("wiatr", "wiatry", "wiatr", "wiatry", "wiatru", "wiatrów", "m"),
    "fogo": ("ogień", "ognie", "ogień", "ognie", "ognia", "ogni", "m"),
    "problema": ("problem", "problemy", "problem", "problemy", "problemu", "problemów", "m"),
    "dia": ("dzień", "dni", "dzień", "dni", "dnia", "dni", "m"),
    "ano": ("rok", "lata", "rok", "lata", "roku", "lat", "m"),
    "tempo": ("czas", "czasy", "czas", "czasy", "czasu", "czasów", "m"),
    "projeto": ("projekt", "projekty", "projekt", "projekty", "projektu", "projektów", "m"),
    "grupo": ("grupa", "grupy", "grupę", "grupy", "grupy", "grup", "f"),
    "mundo": ("świat", "światy", "świat", "światy", "świata", "światów", "m"),
    "computador": ("komputer", "komputery", "komputer", "komputery", "komputera", "komputerów", "m"),
    "telefone": ("telefon", "telefony", "telefon", "telefony", "telefonu", "telefonów", "m"),
    "casa": ("dom", "domy", "dom", "domy", "domu", "domów", "m"),
    "escola": ("szkoła", "szkoły", "szkołę", "szkoły", "szkoły", "szkół", "f"),
    "rua": ("ulica", "ulice", "ulicę", "ulice", "ulicy", "ulic", "f"),
    "cidade": ("miasto", "miasta", "miasto", "miasta", "miasta", "miast", "n"),
    "porta": ("brama", "bramy", "bramę", "bramy", "bramy", "bram", "f"),
    "janela": ("okno", "okna", "okno", "okna", "okna", "okien", "n"),
    "mesa": ("stół", "stoły", "stół", "stoły", "stołu", "stołów", "m"),
    "cadeira": ("krzesło", "krzesła", "krzesło", "krzesła", "krzesła", "krzeseł", "n"),
    "sala": ("sala", "sale", "salę", "sale", "sali", "sal", "f"),
    "cozinha": ("kuchnia", "kuchnie", "kuchnię", "kuchnie", "kuchni", "kuchni", "f"),
    "praia": ("plaża", "plaże", "plażę", "plaże", "plaży", "plaż", "f"),
    "floresta": ("las", "lasy", "las", "lasy", "lasu", "lasów", "m"),
    "montanha": ("góra", "góry", "górę", "góry", "góry", "gór", "f"),
    "ilha": ("wyspa", "wyspy", "wyspę", "wyspy", "wyspy", "wysp", "f"),
    "ponte": ("most", "mosty", "most", "mosty", "mostu", "mostów", "m"),
    "noite": ("noc", "noce", "noc", "noce", "nocy", "nocy", "f"),
    "tarde": ("popołudnie", "popołudnia", "popołudnie", "popołudnia", "popołudnia", "popołudni", "n"),
    "chuva": ("deszcz", "deszcze", "deszcz", "deszcze", "deszczu", "deszczy", "m"),
    "estrela": ("gwiazda", "gwiazdy", "gwiazdę", "gwiazdy", "gwiazdy", "gwiazd", "f"),
    "lua": ("księżyc", "księżyce", "księżyc", "księżyce", "księżyca", "księżyców", "m"),
    "terra": ("ziemia", "ziemie", "ziemię", "ziemie", "ziemi", "ziem", "f"),
    "planta": ("roślina", "rośliny", "roślinę", "rośliny", "rośliny", "roślin", "f"),
    "flor": ("kwiat", "kwiaty", "kwiat", "kwiaty", "kwiatu", "kwiatów", "m"),
    "árvore": ("drzewo", "drzewa", "drzewo", "drzewa", "drzewa", "drzew", "n"),
    "folha": ("liść", "liście", "liść", "liście", "liścia", "liści", "m"),
    "fruta": ("owoc", "owoce", "owoc", "owoce", "owocu", "owoców", "m"),
    "comida": ("jedzenie", "jedzenia", "jedzenie", "jedzenia", "jedzenia", "jedzeń", "n"),
    "música": ("muzyka", "muzyki", "muzykę", "muzyki", "muzyki", "muzyk", "f"),
    "história": ("historia", "historie", "historię", "historie", "historii", "historii", "f"),
    "ideia": ("pomysł", "pomysły", "pomysł", "pomysły", "pomysłu", "pomysłów", "m"),
    "foto": ("zdjęcie", "zdjęcia", "zdjęcie", "zdjęcia", "zdjęcia", "zdjęć", "n"),
    "bolsa": ("torba", "torby", "torbę", "torby", "torby", "toreb", "f"),
    "roupa": ("ubranie", "ubrania", "ubranie", "ubrania", "ubrania", "ubrań", "n"),
    "camisa": ("koszula", "koszule", "koszulę", "koszule", "koszuli", "koszul", "f"),
    "vida": ("życie", "życia", "życie", "życia", "życia", "żyć", "n"),
    "mulher": ("kobieta", "kobiety", "kobietę", "kobiety", "kobiety", "kobiet", "f"),
    "menina": ("dziewczynka", "dziewczynki", "dziewczynkę", "dziewczynki", "dziewczynki", "dziewczynek", "f"),
    "filha": ("córka", "córki", "córkę", "córki", "córki", "córek", "f"),
    "amiga": ("przyjaciółka", "przyjaciółki", "przyjaciółkę", "przyjaciółki", "przyjaciółki", "przyjaciółek", "f"),
    "professora": ("nauczycielka", "nauczycielki", "nauczycielkę", "nauczycielki", "nauczycielki", "nauczycielek", "f"),
    "médica": ("lekarka", "lekarki", "lekarkę", "lekarki", "lekarki", "lekarek", "f"),
    "aluna": ("uczennica", "uczennice", "uczennicę", "uczennice", "uczennicy", "uczennic", "f"),
    "mãe": ("matka", "matki", "matkę", "matki", "matki", "matek", "f"),
    "família": ("rodzina", "rodziny", "rodzinę", "rodziny", "rodziny", "rodzin", "f"),
    "criança": ("dziecko", "dzieci", "dziecko", "dzieci", "dziecka", "dzieci", "n"),
    "hora": ("godzina", "godziny", "godzinę", "godziny", "godziny", "godzin", "f"),
    "semana": ("tydzień", "tygodnie", "tydzień", "tygodnie", "tygodnia", "tygodni", "m"),
    "palavra": ("słowo", "słowa", "słowo", "słowa", "słowa", "słów", "n"),
    "pergunta": ("pytanie", "pytania", "pytanie", "pytania", "pytania", "pytań", "n"),
    "viagem": ("podróż", "podróże", "podróż", "podróże", "podróży", "podróży", "f"),
}

# przymiotnik: forma męska, typ odmiany y / i / cy / dobry / zly
PRZYM = {
    "alto": ("wysoki", "i"), "baixo": ("niski", "i"), "longo": ("długi", "i"),
    "curto": ("krótki", "i"), "largo": ("szeroki", "i"), "pequeno": ("mały", "y"),
    "novo": ("nowy", "y"), "velho": ("stary", "y"), "bonito": ("ładny", "y"),
    "feio": ("brzydki", "i"), "rico": ("bogaty", "y"), "rápido": ("szybki", "i"),
    "lento": ("wolny", "y"), "famoso": ("sławny", "y"), "claro": ("jasny", "y"),
    "escuro": ("ciemny", "y"), "frio": ("zimny", "y"), "limpo": ("czysty", "y"),
    "sujo": ("brudny", "y"), "seco": ("suchy", "y"), "molhado": ("mokry", "y"),
    "cheio": ("pełny", "y"), "vazio": ("pusty", "y"), "inteiro": ("cały", "y"),
    "próximo": ("bliski", "i"), "aberto": ("otwarty", "y"), "fechado": ("zamknięty", "y"),
    "caro": ("drogi", "i"), "barato": ("tani", "i"), "moderno": ("nowoczesny", "y"),
    "antigo": ("dawny", "y"), "público": ("publiczny", "y"), "privado": ("prywatny", "y"),
    "urbano": ("miejski", "i"), "calmo": ("spokojny", "y"), "nervoso": ("zdenerwowany", "y"),
    "animado": ("ożywiony", "y"), "cansado": ("zmęczony", "y"), "ocupado": ("zajęty", "y"),
    "pronto": ("gotowy", "y"), "certo": ("pewny", "y"), "errado": ("błędny", "y"),
    "honesto": ("uczciwy", "y"), "grande": ("duży", "y"), "forte": ("silny", "y"),
    "triste": ("smutny", "y"), "leve": ("lekki", "i"), "breve": ("krótki", "i"),
    "suave": ("łagodny", "y"), "doce": ("słodki", "i"), "quente": ("gorący", "cy"),
    "recente": ("niedawny", "y"), "diferente": ("różny", "y"), "importante": ("ważny", "y"),
    "interessante": ("ciekawy", "y"), "excelente": ("doskonały", "y"), "enorme": ("ogromny", "y"),
    "verde": ("zielony", "y"), "livre": ("swobodny", "y"), "pobre": ("biedny", "y"),
    "brilhante": ("błyszczący", "cy"), "inteligente": ("mądry", "y"), "constante": ("stały", "y"),
    "distante": ("daleki", "i"), "frequente": ("częsty", "y"), "paciente": ("cierpliwy", "y"),
    "azul": ("niebieski", "i"), "legal": ("fajny", "y"), "final": ("końcowy", "y"),
    "normal": ("normalny", "y"), "total": ("całkowity", "y"), "oficial": ("oficjalny", "y"),
    "pessoal": ("osobisty", "y"), "anual": ("roczny", "y"), "natural": ("naturalny", "y"),
    "cultural": ("kulturalny", "y"), "nacional": ("narodowy", "y"), "tradicional": ("tradycyjny", "y"),
    "especial": ("specjalny", "y"), "comercial": ("handlowy", "y"), "local": ("lokalny", "y"),
    "geral": ("ogólny", "y"), "digital": ("cyfrowy", "y"), "profissional": ("zawodowy", "y"),
    "original": ("oryginalny", "y"), "principal": ("główny", "y"), "popular": ("popularny", "y"),
    "familiar": ("rodzinny", "y"), "particular": ("szczególny", "y"), "regular": ("regularny", "y"),
    "singular": ("pojedynczy", "y"), "circular": ("okrągły", "y"), "superior": ("nadrzędny", "y"),
    "similar": ("podobny", "y"), "feliz": ("szczęśliwy", "y"), "capaz": ("zdolny", "y"),
    "veloz": ("prędki", "i"), "feroz": ("groźny", "y"), "bom": ("dobry", "dobry"),
    "mau": ("zły", "zly"),
}

# klasa: am, uje, isz, ysz, esz, aje, je, oi, spec
# past = temat czasu przeszłego niedokonanego, perf = dokonanego
CZASOWNIKI = {
    "amar": ("kochać", "am", "koch", "kocha", "pokocha", "kochaj", "kochaj", False, "kochany", "pokochany"),
    "olhar": ("patrzeć", "ysz", "patrz", "patrzy", "popatrzy", "patrz", "patrz", False, "patrzony", "popatrzony"),
    "escutar": ("słuchać", "am", "słuch", "słucha", "posłucha", "słuchaj", "słuchaj", False, "słuchany", "posłuchany"),
    "chamar": ("wołać", "am", "woł", "woła", "zawoła", "wołaj", "wołaj", False, "wołany", "zawołany"),
    "comprar": ("kupować", "uje", "kup", "kupowa", "kupi", "kup", "kupuj", False, "kupowany", "kupiony"),
    "usar": ("używać", "am", "używ", "używa", "uży", "używaj", "używaj", False, "używany", "użyty"),
    "lavar": ("zmywać", "am", "zmyw", "zmywa", "zmy", "zmywaj", "zmywaj", False, "zmywany", "zmyty"),
    "preparar": ("przygotowywać", "uje", "przygotow", "przygotowywa", "przygotowa", "przygotuj", "przygotowuj", False, "przygotowywany", "przygotowany"),
    "cortar": ("kroić", "oi", "kro", "kroi", "pokroi", "krój", "krój", False, "krojony", "pokrojony"),
    "buscar": ("szukać", "am", "szuk", "szuka", "poszuka", "szukaj", "szukaj", False, "szukany", "poszukany"),
    "deixar": ("zostawiać", "am", "zostaw", "zostawia", "zostawi", "zostawiaj", "zostawiaj", False, "zostawiany", "zostawiony"),
    "levar": ("zabierać", "am", "zabier", "zabiera", "zabra", "zabieraj", "zabieraj", False, "zabierany", "zabrany"),
    "mostrar": ("pokazywać", "uje", "pokaz", "pokazywa", "pokaza", "pokaż", "pokazuj", False, "pokazywany", "pokazany"),
    "fechar": ("zamykać", "am", "zamyk", "zamyka", "zamkną", "zamknij", "zamykaj", False, "zamykany", "zamknięty"),
    "ganhar": ("wygrywać", "am", "wygryw", "wygrywa", "wygra", "wygraj", "wygrywaj", False, "wygrywany", "wygrany"),
    "criar": ("tworzyć", "ysz", "tworz", "tworzy", "stworzy", "twórz", "twórz", False, "tworzony", "stworzony"),
    "formar": ("kształtować", "uje", "kształt", "kształtowa", "ukształtowa", "kształtuj", "kształtuj", False, "kształtowany", "ukształtowany"),
    "ajudar": ("pomagać", "am", "pomag", "pomaga", "pomog", "pomagaj", "pomagaj", False, "pomagany", "pomagany"),
    "convidar": ("zapraszać", "am", "zaprasz", "zaprasza", "zaprosi", "zapraszaj", "zapraszaj", False, "zapraszany", "zaproszony"),
    "esperar": ("czekać", "am", "czek", "czeka", "poczeka", "czekaj", "czekaj", False, "czekany", "poczekany"),
    "pagar": ("płacić", "isz", "płac", "płaci", "zapłaci", "zapłać", "płać", False, "płacony", "zapłacony"),
    "explicar": ("wyjaśniać", "am", "wyjaśn", "wyjaśnia", "wyjaśni", "wyjaśnij", "wyjaśniaj", False, "wyjaśniany", "wyjaśniony"),
    "encontrar": ("znajdować", "uje", "znajd", "znajdowa", "znalaz", "znajdź", "znajduj", False, "znajdowany", "znaleziony"),
    "esconder": ("chować", "am", "chow", "chowa", "schowa", "schowaj", "chowaj", False, "chowany", "schowany"),
    "contar": ("opowiadać", "am", "opowiad", "opowiada", "opowiedzia", "opowiedz", "opowiadaj", False, "opowiadany", "opowiedziany"),
    "perguntar": ("pytać", "am", "pyt", "pyta", "zapyta", "zapytaj", "pytaj", False, "pytany", "zapytany"),
    "aceitar": ("akceptować", "uje", "akcept", "akceptowa", "zaakceptowa", "akceptuj", "akceptuj", False, "akceptowany", "zaakceptowany"),
    "recusar": ("odmawiać", "am", "odmaw", "odmawia", "odmówi", "odmów", "odmawiaj", False, "odmawiany", "odmówiony"),
    "trocar": ("wymieniać", "am", "wymien", "wymienia", "wymieni", "wymień", "wymieniaj", False, "wymieniany", "wymieniony"),
    "assinar": ("podpisywać", "uje", "podpis", "podpisywa", "podpisa", "podpisz", "podpisuj", False, "podpisywany", "podpisany"),
    "desenhar": ("rysować", "uje", "rys", "rysowa", "narysowa", "narysuj", "rysuj", False, "rysowany", "narysowany"),
    "pintar": ("malować", "uje", "mal", "malowa", "namalowa", "namaluj", "maluj", False, "malowany", "namalowany"),
    "limpar": ("sprzątać", "am", "sprząt", "sprząta", "posprząta", "posprzątaj", "sprzątaj", False, "sprzątany", "posprzątany"),
    "quebrar": ("łamać", "am", "łam", "łama", "złama", "złam", "łamaj", False, "łamany", "złamany"),
    "guardar": ("przechowywać", "uje", "przechow", "przechowywa", "przechowa", "przechowaj", "przechowuj", False, "przechowywany", "przechowany"),
    "enviar": ("wysyłać", "am", "wysył", "wysyła", "wysła", "wyślij", "wysyłaj", False, "wysyłany", "wysłany"),
    "entregar": ("wręczać", "am", "wręcz", "wręcza", "wręczy", "wręcz", "wręczaj", False, "wręczany", "wręczony"),
    "apresentar": ("przedstawiać", "am", "przedstaw", "przedstawia", "przedstawi", "przedstaw", "przedstawiaj", False, "przedstawiany", "przedstawiony"),
    "visitar": ("odwiedzać", "am", "odwiedz", "odwiedza", "odwiedzi", "odwiedź", "odwiedzaj", False, "odwiedzany", "odwiedzony"),
    "acompanhar": ("towarzyszyć", "ysz", "towarzysz", "towarzyszy", "potowarzyszy", "towarzysz", "towarzysz", False, "towarzyszony", "potowarzyszony"),
    "começar": ("zaczynać", "am", "zaczyn", "zaczyna", "zaczą", "zacznij", "zaczynaj", False, "zaczynany", "zaczęty"),
    "vender": ("sprzedawać", "aje", "sprzed", "sprzedawa", "sprzeda", "sprzedaj", "sprzedawaj", False, "sprzedawany", "sprzedany"),
    "comer": ("jeść", "spec", "jedz", "jad", "zjad", "zjedz", "jedz", False, "jedzony", "zjedzony"),
    "beber": ("pić", "je", "pi", "pi", "wypi", "wypij", "pij", False, "pity", "wypity"),
    "aprender": ("uczyć się", "isz", "ucz", "uczy", "nauczy", "naucz", "ucz", True, "uczony", "nauczony"),
    "receber": ("dostawać", "aje", "dost", "dostawa", "dosta", "dostawaj", "dostawaj", False, "dostawany", "dostany"),
    "corrigir": ("poprawiać", "am", "popraw", "poprawia", "poprawi", "popraw", "poprawiaj", False, "poprawiany", "poprawiony"),
    "partir": ("dzielić", "isz", "dziel", "dzieli", "podzieli", "podziel", "dziel", False, "dzielony", "podzielony"),
    "decidir": ("decydować", "uje", "decyd", "decydowa", "zdecydowa", "zdecyduj", "decyduj", False, "decydowany", "zdecydowany"),
    "permitir": ("pozwalać", "am", "pozwal", "pozwala", "pozwoli", "pozwól", "pozwalaj", False, "pozwalany", "pozwolony"),
    "chegar": ("docierać", "am", "docier", "dociera", "dotar", "dotrzyj", "docieraj", False, None, None),
    "entrar": ("wchodzić", "isz", "wchodz", "wchodzi", "wchodzi", "wejdź", "wchodź", False, None, None),
    "morar": ("mieszkać", "am", "mieszk", "mieszka", "zamieszka", "mieszkaj", "mieszkaj", False, None, None),
    "trabalhar": ("pracować", "uje", "prac", "pracowa", "popracowa", "pracuj", "pracuj", False, None, None),
    "andar": ("chodzić", "isz", "chodz", "chodzi", "chodzi", "chodź", "chodź", False, None, None),
    "viajar": ("podróżować", "uje", "podróż", "podróżowa", "podróżowa", "podróżuj", "podróżuj", False, None, None),
    "caminhar": ("maszerować", "uje", "maszer", "maszerowa", "pomaszerowa", "maszeruj", "maszeruj", False, None, None),
    "nadar": ("pływać", "am", "pływ", "pływa", "popływa", "pływaj", "pływaj", False, None, None),
    "correr": ("biegać", "am", "bieg", "biega", "pobieg", "biegnij", "biegaj", False, None, None),
    "voltar": ("wracać", "am", "wrac", "wraca", "wróci", "wróć", "wracaj", False, None, None),
    "chorar": ("płakać", "esz", "płacz", "płaka", "popłaka", "płacz", "płacz", False, None, None),
    "gritar": ("krzyczeć", "ysz", "krzycz", "krzycza", "krzykną", "krzycz", "krzycz", False, None, None),
    "descansar": ("odpoczywać", "am", "odpoczyw", "odpoczywa", "odpoczą", "odpoczywaj", "odpoczywaj", False, None, None),
    "brincar": ("bawić się", "isz", "baw", "bawi", "pobawi", "baw", "baw", True, None, None),
    "permanecer": ("zostawać", "aje", "zost", "zostawa", "zosta", "zostań", "zostawaj", False, None, None),
    "dançar": ("tańczyć", "ysz", "tańcz", "tańczy", "zatańczy", "tańcz", "tańcz", False, None, None),
    "almoçar": ("obiadować", "uje", "obiad", "obiadowa", "obiadowa", "obiaduj", "obiaduj", False, None, None),
    "jantar": ("wieczerzać", "am", "wieczerz", "wieczerza", "wieczerza", "wieczerzaj", "wieczerzaj", False, None, None),
    "crescer": ("wyrastać", "am", "wyrast", "wyrasta", "wyrasta", "wyrastaj", "wyrastaj", False, None, None),
    "nascer": ("rodzić się", "isz", "rodz", "rodzi", "urodzi", "rodź", "rodź", True, None, None),
    "viver": ("żyć", "je", "ży", "ży", "przeży", "żyj", "żyj", False, None, None),
    "morrer": ("umierać", "am", "umier", "umiera", "umar", "umieraj", "umieraj", False, None, None),
    "existir": ("istnieć", "spec", "istniej", "istnia", "zaistnia", "istniej", "istniej", False, None, None),
    "aparecer": ("pojawiać się", "am", "pojaw", "pojawia", "pojawi", "pojawiaj", "pojawiaj", True, None, None),
    "acontecer": ("zdarzać się", "am", "zdarz", "zdarza", "zdarzy", "zdarzaj", "zdarzaj", True, None, None),
    "descer": ("schodzić", "isz", "schodz", "schodzi", "schodzi", "zejdź", "schodź", False, None, None),
    "ficar": ("zostawać", "aje", "zost", "zostawa", "zosta", "zostań", "zostawaj", False, None, None),
    "acordar": ("budzić się", "isz", "budz", "budzi", "obudzi", "budź", "budź", True, None, None),
    "pular": ("skakać", "esz", "skacz", "skaka", "skoczy", "skacz", "skacz", False, None, None),
    "voar": ("latać", "am", "lat", "lata", "polecia", "lataj", "lataj", False, None, None),
    "levantar": ("wstawać", "aje", "wst", "wstawa", "wsta", "wstań", "wstawaj", False, None, None),
    "sentar": ("siadać", "am", "siad", "siada", "usiad", "usiądź", "siadaj", False, None, None),
    "deitar": ("kłaść się", "spec", "kład", "kład", "położy", "połóż", "kładź", True, None, None),
    "barbear": ("golić się", "isz", "gol", "goli", "ogoli", "ogol", "gol", True, None, None),
    "pentear": ("czesać się", "esz", "czesz", "czesa", "uczesa", "uczesz", "czesz", True, None, None),
    "casar": ("żenić się", "isz", "żen", "żeni", "ożeni", "ożeń", "żeń", True, None, None),
    "aproximar": ("zbliżać się", "am", "zbliż", "zbliża", "zbliży", "zbliż", "zbliżaj", True, None, None),
    "afastar": ("oddalać się", "am", "oddal", "oddala", "oddali", "oddal", "oddalaj", True, None, None),
    "machucar": ("ranić się", "isz", "ran", "rani", "zrani", "zrań", "rań", True, None, None),
    "arrepender": ("żałować", "uje", "żał", "żałowa", "pożałowa", "żałuj", "żałuj", False, None, None),
    "queixar": ("skarżyć się", "ysz", "skarż", "skarży", "poskarży", "skarż", "skarż", True, None, None),
    "alegrar": ("cieszyć się", "ysz", "ciesz", "cieszy", "ucieszy", "ciesz", "ciesz", True, None, None),
    "preocupar": ("martwić się", "isz", "martw", "martwi", "zmartwi", "martw", "martw", True, None, None),
    "esforçar": ("starać się", "am", "star", "stara", "postara", "postaraj", "staraj", True, None, None),
    "acostumar": ("przyzwyczajać się", "am", "przyzwyczaj", "przyzwyczaja", "przyzwyczai", "przyzwyczaj", "przyzwyczajaj", True, None, None),
    "zangar": ("denerwować się", "uje", "denerw", "denerwowa", "zdenerwowa", "denerwuj", "denerwuj", True, None, None),
    "lembrar": ("pamiętać", "am", "pamięt", "pamięta", "zapamięta", "zapamiętaj", "pamiętaj", False, None, None),
    "separar": ("rozstawać się", "aje", "rozst", "rozstawa", "rozsta", "rozstań", "rozstawaj", True, None, None),
    "interessar": ("interesować się", "uje", "interes", "interesowa", "zainteresowa", "interesuj", "interesuj", True, None, None),
    "apaixonar": ("zakochiwać się", "uje", "zakoch", "zakochiwa", "zakocha", "zakochaj", "zakochuj", True, None, None),
}

SPEC_PRES = {
    "jeść": ["jem", "jesz", "je", "jemy", "jecie", "jedzą"],
    "istnieć": ["istnieję", "istniejesz", "istnieje", "istniejemy", "istniejecie", "istnieją"],
    "kłaść się": ["kładę", "kładziesz", "kładzie", "kładziemy", "kładziecie", "kładą"],
}

ZAIMEK_MEN = {
    "eu_m": "ja (mężczyzna)", "eu_f": "ja (kobieta)",
    "voce_m": "ty (mężczyzna)", "voce_f": "ty (kobieta)",
    "ele": "on", "ela": "ona",
    "nos_m": "my (mężczyźni)", "nos_f": "my (kobiety)",
    "voces_m": "wy (mężczyźni)", "voces_f": "wy (kobiety)",
    "eles": "oni", "elas": "one",
}

ZAIMEK_NOM = {
    "eu_m": "ja", "eu_f": "ja", "voce_m": "ty", "voce_f": "ty",
    "ele": "on", "ela": "ona", "nos_m": "my", "nos_f": "my",
    "voces_m": "wy", "voces_f": "wy", "eles": "oni", "elas": "one",
}
ZAIMEK_ACC = {
    "eu_m": "mnie", "eu_f": "mnie", "voce_m": "cię", "voce_f": "cię",
    "ele": "go", "ela": "ją", "nos_m": "nas", "nos_f": "nas",
    "voces_m": "was", "voces_f": "was", "eles": "ich", "elas": "je",
}
ZAIMEK_GEN = {
    "eu_m": "mnie", "eu_f": "mnie", "voce_m": "cię", "voce_f": "cię",
    "ele": "go", "ela": "jej", "nos_m": "nas", "nos_f": "nas",
    "voces_m": "was", "voces_f": "was", "eles": "ich", "elas": "ich",
}

NAZWA_CZASU_PL = {
    "presente": "teraźniejszy",
    "imperfeito": "przeszły niedokonany",
    "perfeito": "przeszły dokonany",
    "mqp": "zaprzeszły",
    "futuro": "przyszły",
    "perfeito_composto": "przeszły złożony",
    "mqp_composto": "zaprzeszły złożony",
    "futuro_composto": "przyszły złożony",
    "condicional": "przypuszczający",
    "condicional_composto": "przypuszczający złożony",
}

KONCOWKI = {
    "am": ["am", "asz", "a", "amy", "acie", "ają"],
    "uje": ["uję", "ujesz", "uje", "ujemy", "ujecie", "ują"],
    "isz": ["ę", "isz", "i", "imy", "icie", "ą"],
    "ysz": ["ę", "ysz", "y", "ymy", "ycie", "ą"],
    "esz": ["ę", "esz", "e", "emy", "ecie", "ą"],
    "aje": ["aję", "ajesz", "aje", "ajemy", "ajecie", "ają"],
    "je": ["ję", "jesz", "je", "jemy", "jecie", "ją"],
    "oi": ["ję", "isz", "i", "imy", "icie", "ją"],
}

JEST = ["jestem", "jesteś", "jest", "jesteśmy", "jesteście", "są"]
BEDZIE = ["będę", "będziesz", "będzie", "będziemy", "będziecie", "będą"]
ZOSTANIE = ["zostanę", "zostaniesz", "zostanie", "zostaniemy", "zostaniecie", "zostaną"]


def _idx(osoba, num):
    return {"1s": 0, "2s": 1, "3s": 2, "1p": 3, "2p": 4, "3p": 5}[osoba + num]


def _zywotny_lp(rodzaj):
    return rodzaj == "mp"


def _meskoosobowa_lm(rodzaj):
    return rodzaj == "mp"


def odmien_przym(forma, typ, rodzaj, num, przyp, zywotny):
    if typ == "zly":
        tabela = {
            ("m", "s", "nom"): "zły", ("m", "s", "acc"): "złego" if zywotny else "zły", ("m", "s", "gen"): "złego",
            ("f", "s", "nom"): "zła", ("f", "s", "acc"): "złą", ("f", "s", "gen"): "złej",
            ("n", "s", "nom"): "złe", ("n", "s", "acc"): "złe", ("n", "s", "gen"): "złego",
            ("mp", "p", "nom"): "źli", ("mp", "p", "acc"): "złych", ("mp", "p", "gen"): "złych",
        }
        if (rodzaj, num, przyp) in tabela:
            return tabela[(rodzaj, num, przyp)]
        if num == "p" and przyp == "gen":
            return "złych"
        if num == "p":
            return "złe"
        return "zły"
    if typ == "dobry":
        tabela = {
            ("m", "s", "nom"): "dobry", ("m", "s", "acc"): "dobrego" if zywotny else "dobry", ("m", "s", "gen"): "dobrego",
            ("f", "s", "nom"): "dobra", ("f", "s", "acc"): "dobrą", ("f", "s", "gen"): "dobrej",
            ("n", "s", "nom"): "dobre", ("n", "s", "acc"): "dobre", ("n", "s", "gen"): "dobrego",
            ("mp", "p", "nom"): "dobrzy", ("mp", "p", "acc"): "dobrych", ("mp", "p", "gen"): "dobrych",
        }
        if (rodzaj, num, przyp) in tabela:
            return tabela[(rodzaj, num, przyp)]
        if num == "p" and przyp == "gen":
            return "dobrych"
        if num == "p":
            return "dobre"
        return "dobry"

    if typ == "i":
        temat = forma[:-1]
        lm_meska = temat[:-1] + "cy" if temat.endswith(("k", "g")) else temat + "i"
        if temat.endswith("g"):
            lm_meska = temat[:-1] + "dzy"
        if temat.endswith("k"):
            lm_meska = temat[:-1] + "cy"
        formy = {
            ("m", "s", "nom"): temat + "i",
            ("m", "s", "acc"): temat + "iego" if zywotny else temat + "i",
            ("m", "s", "gen"): temat + "iego",
            ("f", "s", "nom"): temat + "a",
            ("f", "s", "acc"): temat + "ą",
            ("f", "s", "gen"): temat + "iej",
            ("n", "s", "nom"): temat + "ie",
            ("n", "s", "acc"): temat + "ie",
            ("n", "s", "gen"): temat + "iego",
            ("mp", "p", "nom"): lm_meska,
            ("mp", "p", "acc"): temat + "ich",
            ("mp", "p", "gen"): temat + "ich",
        }
    else:
        # y oraz cy
        temat = forma[:-1]
        lm_meska = forma if typ == "cy" else temat + "i"
        formy = {
            ("m", "s", "nom"): temat + "y",
            ("m", "s", "acc"): temat + "ego" if zywotny else temat + "y",
            ("m", "s", "gen"): temat + "ego",
            ("f", "s", "nom"): temat + "a",
            ("f", "s", "acc"): temat + "ą",
            ("f", "s", "gen"): temat + "ej",
            ("n", "s", "nom"): temat + "e",
            ("n", "s", "acc"): temat + "e",
            ("n", "s", "gen"): temat + "ego",
            ("mp", "p", "nom"): lm_meska,
            ("mp", "p", "acc"): temat + "ych",
            ("mp", "p", "gen"): temat + "ych",
        }
    if (rodzaj, num, przyp) in formy:
        return formy[(rodzaj, num, przyp)]
    if num == "p" and przyp == "gen":
        return temat + ("ich" if typ == "i" else "ych")
    if num == "p":
        return temat + ("ie" if typ == "i" else "e")
    return forma


DETY = {
    "def": {
        ("m", "s", "nom"): "ten", ("m", "s", "acc"): "ten", ("m", "s", "gen"): "tego",
        ("m", "s", "acc_z"): "tego",
        ("f", "s", "nom"): "ta", ("f", "s", "acc"): "tę", ("f", "s", "gen"): "tej",
        ("n", "s", "nom"): "to", ("n", "s", "acc"): "to", ("n", "s", "gen"): "tego",
        ("mp", "p", "nom"): "ci", ("mp", "p", "acc"): "tych", ("mp", "p", "gen"): "tych",
        ("p", "nom"): "te", ("p", "acc"): "te", ("p", "gen"): "tych",
    },
    "indef": {
        ("m", "s", "nom"): "jakiś", ("m", "s", "acc"): "jakiś", ("m", "s", "gen"): "jakiegoś",
        ("m", "s", "acc_z"): "jakiegoś",
        ("f", "s", "nom"): "jakaś", ("f", "s", "acc"): "jakąś", ("f", "s", "gen"): "jakiejś",
        ("n", "s", "nom"): "jakieś", ("n", "s", "acc"): "jakieś", ("n", "s", "gen"): "jakiegoś",
        ("mp", "p", "nom"): "jacyś", ("mp", "p", "acc"): "jakichś", ("mp", "p", "gen"): "jakichś",
        ("p", "nom"): "jakieś", ("p", "acc"): "jakieś", ("p", "gen"): "jakichś",
    },
    "meu": {
        ("m", "s", "nom"): "mój", ("m", "s", "acc"): "mój", ("m", "s", "gen"): "mojego",
        ("m", "s", "acc_z"): "mojego",
        ("f", "s", "nom"): "moja", ("f", "s", "acc"): "moją", ("f", "s", "gen"): "mojej",
        ("n", "s", "nom"): "moje", ("n", "s", "acc"): "moje", ("n", "s", "gen"): "mojego",
        ("mp", "p", "nom"): "moi", ("mp", "p", "acc"): "moich", ("mp", "p", "gen"): "moich",
        ("p", "nom"): "moje", ("p", "acc"): "moje", ("p", "gen"): "moich",
    },
    "nosso": {
        ("m", "s", "nom"): "nasz", ("m", "s", "acc"): "nasz", ("m", "s", "gen"): "naszego",
        ("m", "s", "acc_z"): "naszego",
        ("f", "s", "nom"): "nasza", ("f", "s", "acc"): "naszą", ("f", "s", "gen"): "naszej",
        ("n", "s", "nom"): "nasze", ("n", "s", "acc"): "nasze", ("n", "s", "gen"): "naszego",
        ("mp", "p", "nom"): "nasi", ("mp", "p", "acc"): "naszych", ("mp", "p", "gen"): "naszych",
        ("p", "nom"): "nasze", ("p", "acc"): "nasze", ("p", "gen"): "naszych",
    },
    "este": None,
    "esse": None,
    "aquele": {
        ("m", "s", "nom"): "tamten", ("m", "s", "acc"): "tamten", ("m", "s", "gen"): "tamtego",
        ("m", "s", "acc_z"): "tamtego",
        ("f", "s", "nom"): "tamta", ("f", "s", "acc"): "tamtą", ("f", "s", "gen"): "tamtej",
        ("n", "s", "nom"): "tamto", ("n", "s", "acc"): "tamto", ("n", "s", "gen"): "tamtego",
        ("mp", "p", "nom"): "tamci", ("mp", "p", "acc"): "tamtych", ("mp", "p", "gen"): "tamtych",
        ("p", "nom"): "tamte", ("p", "acc"): "tamte", ("p", "gen"): "tamtych",
    },
    "outro": {
        ("m", "s", "nom"): "inny", ("m", "s", "acc"): "inny", ("m", "s", "gen"): "innego",
        ("m", "s", "acc_z"): "innego",
        ("f", "s", "nom"): "inna", ("f", "s", "acc"): "inną", ("f", "s", "gen"): "innej",
        ("n", "s", "nom"): "inne", ("n", "s", "acc"): "inne", ("n", "s", "gen"): "innego",
        ("mp", "p", "nom"): "inni", ("mp", "p", "acc"): "innych", ("mp", "p", "gen"): "innych",
        ("p", "nom"): "inne", ("p", "acc"): "inne", ("p", "gen"): "innych",
    },
    "algum": None,
}
DETY["este"] = DETY["def"]
DETY["esse"] = DETY["def"]
DETY["algum"] = DETY["indef"]


def _forma_rzecz(dane, num, przyp):
    nom, nom_pl, acc, acc_pl, gen, gen_pl, _rodzaj = dane
    if num == "s":
        return {"nom": nom, "acc": acc, "gen": gen}[przyp]
    return {"nom": nom_pl, "acc": acc_pl, "gen": gen_pl}[przyp]


def _det(det, rodzaj, num, przyp, zywotny):
    if not det:
        return ""
    tabela = DETY[det]
    if num == "s" and rodzaj == "mp":
        rodzaj = "m"
    if num == "s" and rodzaj == "m" and przyp == "acc" and zywotny:
        return tabela[("m", "s", "acc_z")]
    if num == "p" and rodzaj == "mp":
        return tabela[("mp", "p", przyp)]
    if num == "p":
        return tabela[("p", przyp)]
    return tabela[(rodzaj, "s", przyp)]


def fraza_pl(spec, przyp):
    if spec[0] == "z":
        klucz = spec[1]
        if przyp == "nom":
            return ZAIMEK_NOM[klucz]
        if przyp == "gen":
            return ZAIMEK_GEN[klucz]
        return ZAIMEK_ACC[klucz]
    _, noun, num, det, adj = spec
    dane = RZECZ[noun]
    rodzaj = dane[6]
    zywotny = _zywotny_lp(rodzaj) and num == "s"
    rodzaj_adj = "m" if rodzaj == "mp" and num == "s" else rodzaj
    czesci = []
    det_slowo = _det(det, rodzaj if num == "s" else rodzaj, num, przyp, zywotny)
    if det_slowo:
        czesci.append(det_slowo)
    if adj:
        forma, typ = PRZYM[adj]
        czesci.append(odmien_przym(forma, typ, rodzaj_adj, num, przyp, zywotny or rodzaj == "mp"))
    czesci.append(_forma_rzecz(dane, num, przyp))
    return " ".join(czesci)


def _osoba(spec):
    if spec[0] == "z":
        klucz = spec[1]
        if klucz.startswith("eu"):
            return "1", "s", "m" if klucz.endswith("_m") else "f"
        if klucz.startswith("voce") and not klucz.startswith("voces"):
            return "2", "s", "m" if klucz.endswith("_m") else "f"
        if klucz.startswith("voces"):
            return "2", "p", "mp" if klucz.endswith("_m") else "f"
        if klucz.startswith("nos"):
            return "1", "p", "mp" if klucz.endswith("_m") else "f"
        if klucz == "ele":
            return "3", "s", "m"
        if klucz == "ela":
            return "3", "s", "f"
        if klucz == "eles":
            return "3", "p", "mp"
        return "3", "p", "f"
    _, noun, num, _, _ = spec
    rodzaj = RZECZ[noun][6]
    if num == "p" and rodzaj == "mp":
        return "3", "p", "mp"
    if num == "p":
        return "3", "p", rodzaj
    return "3", "s", rodzaj


def _przeszly(temat, osoba, num, rodzaj):
    if num == "s":
        if osoba == "1":
            return temat + ("łem" if rodzaj == "m" else "łam")
        if osoba == "2":
            return temat + ("łeś" if rodzaj == "m" else "łaś")
        if rodzaj == "f":
            return temat + "ła"
        if rodzaj == "n":
            return temat + "ło"
        return temat + "ł"
    virile = rodzaj == "mp"
    kon = "li" if virile else "ły"
    if osoba == "1":
        return temat + kon + "śmy"
    if osoba == "2":
        return temat + kon + "ście"
    return temat + kon


def _przypuszczajacy(temat, osoba, num, rodzaj):
    if num == "s":
        if osoba == "1":
            return temat + ("łbym" if rodzaj == "m" else "łabym")
        if osoba == "2":
            return temat + ("łbyś" if rodzaj == "m" else "łabyś")
        if rodzaj == "f":
            return temat + "łaby"
        if rodzaj == "n":
            return temat + "łoby"
        return temat + "łby"
    virile = rodzaj == "mp"
    if osoba == "1":
        return temat + ("libyśmy" if virile else "łybyśmy")
    if osoba == "2":
        return temat + ("libyście" if virile else "łybyście")
    return temat + ("liby" if virile else "łyby")


def _teraz(dane, osoba, num):
    _pl, klasa, temat, _past, _perf, _imp, _imp_neg, _sie, _ppp, _ppp2 = dane
    if klasa == "spec":
        return SPEC_PRES[_pl][_idx(osoba, num)]
    return temat + KONCOWKI[klasa][_idx(osoba, num)]


def _rozkaźnik(imp, num):
    if num == "p":
        return imp + "cie"
    return imp


def _odmien_ppp(ppp, rodzaj, num):
    zywotny = rodzaj == "mp" and num == "s"
    rodzaj_f = "mp" if rodzaj == "mp" and num == "p" else rodzaj
    if ppp == "zły":
        return odmien_przym(ppp, "zly", rodzaj_f, num, "nom", zywotny)
    if ppp.endswith("y"):
        return odmien_przym(ppp, "y", rodzaj_f, num, "nom", zywotny or rodzaj == "mp")
    return ppp


def orzeczenie_pl(verbo, czas, osoba, num, rodzaj, przeczenie, imperatyw, bierna):
    dane = CZASOWNIKI[verbo]
    pl, _klasa, _temat, past, perf, imp, imp_neg, sie, ppp, ppp2 = dane
    temat_dok = perf or past
    ppp_dok = ppp2 or ppp

    if bierna:
        imieslow = _odmien_ppp(ppp_dok if czas in ("perfeito", "mqp", "futuro", "condicional", "mqp_composto", "futuro_composto", "condicional_composto") else (ppp or ppp_dok), rodzaj, num)
        if imperatyw:
            slowo = "niech " + ("nie " if przeczenie else "") + ZOSTANIE[_idx(osoba, num)]
        elif czas in ("perfeito", "mqp", "mqp_composto"):
            slowo = _przeszly("zosta", osoba, num, rodzaj)
        elif czas in ("futuro", "futuro_composto"):
            slowo = ZOSTANIE[_idx(osoba, num)]
        elif czas in ("condicional", "condicional_composto"):
            slowo = _przypuszczajacy("zosta", osoba, num, rodzaj)
        elif czas == "imperfeito":
            slowo = _przeszly("by", osoba, num, rodzaj)
        else:
            slowo = JEST[_idx(osoba, num)]
        if przeczenie and not imperatyw:
            slowo = "nie " + slowo
        return f"{slowo} {imieslow}"

    if imperatyw:
        forma = _rozkaźnik(imp_neg if przeczenie else imp, num)
        if przeczenie:
            forma = "nie " + forma
        if sie:
            forma += " się"
        return forma

    if czas == "presente":
        forma = _teraz(dane, osoba, num)
    elif czas == "imperfeito":
        forma = _przeszly(past, osoba, num, rodzaj)
    elif czas in ("perfeito", "mqp"):
        forma = _przeszly(temat_dok, osoba, num, rodzaj)
    elif czas == "futuro":
        forma = BEDZIE[_idx(osoba, num)] + " " + pl
    elif czas == "condicional":
        forma = _przypuszczajacy(temat_dok, osoba, num, rodzaj)
    elif czas == "perfeito_composto":
        forma = "od jakiegoś czasu " + _teraz(dane, osoba, num)
    elif czas == "mqp_composto":
        forma = "wcześniej " + _przeszly(temat_dok, osoba, num, rodzaj)
    elif czas == "futuro_composto":
        forma = BEDZIE[_idx(osoba, num)] + " już " + pl
    else:
        forma = "wcześniej " + _przypuszczajacy(temat_dok, osoba, num, rodzaj)

    if przeczenie:
        if forma.startswith("od jakiegoś czasu "):
            forma = "od jakiegoś czasu nie " + forma[len("od jakiegoś czasu "):]
        elif forma.startswith("wcześniej "):
            forma = "wcześniej nie " + forma[len("wcześniej "):]
        else:
            forma = "nie " + forma
    if sie and " się" not in pl:
        if " " in forma and not forma.startswith("nie "):
            pierwsze, reszta = forma.split(" ", 1)
            forma = f"{pierwsze} się {reszta}"
        else:
            forma += " się"
    elif sie and pl.endswith(" się") and not forma.endswith(" się"):
        forma += " się"
    return forma


def przetlumacz(czas, verbo, podmiot, dopelnienie=None, agens=None,
                przeczenie=False, pytanie=False, strona="czynna", imperatyw=False):
    osoba, num, rodzaj = _osoba(podmiot)
    bierna = strona == "bierna"
    orzeczenie = orzeczenie_pl(verbo, czas, osoba, num, rodzaj, przeczenie, imperatyw, bierna)
    czesci = []
    if imperatyw and bierna:
        czesci.append(orzeczenie)
        czesci.append(fraza_pl(podmiot, "nom"))
    elif not imperatyw:
        czesci.append(fraza_pl(podmiot, "nom"))
        czesci.append(orzeczenie)
    else:
        czesci.append(orzeczenie)
    if dopelnienie is not None and not bierna:
        przypadek = "gen" if przeczenie else "acc"
        czesci.append(fraza_pl(dopelnienie, przypadek))
    if agens is not None:
        czesci.append("przez " + fraza_pl(agens, "acc"))
    tekst = " ".join(czesci)
    tekst = tekst[0].upper() + tekst[1:]
    if pytanie:
        return "Czy " + tekst[0].lower() + tekst[1:] + "?"
    if imperatyw:
        return tekst + "."
    return tekst + "."


def sprawdz_slownik(rzeczowniki, czasowniki, przymiotniki):
    brak = [s for s in rzeczowniki if s not in RZECZ]
    brak += [s for s, _t in czasowniki if s not in CZASOWNIKI]
    brak += [s for s in przymiotniki if s not in PRZYM]
    if brak:
        raise SystemExit("brak tłumaczenia: " + ", ".join(brak))
