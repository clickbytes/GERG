# ANDROMEDA — pełny kontekst i streszczenie rozmowy

**Data rozmowy:** 6 grudnia 2026 r.  
**Przeznaczenie:** przekazanie kontekstu kolejnemu agentowi badawczemu i programistycznemu.  
**Dokument uzupełniający:** `ANDROMEDA_MASTER_RESEARCH.md` — specyfikacja techniczna, zależności, architektura i roadmapa.  
**Status:** ustalenia koncepcyjne, proponowane eksperymenty i audyt dokumentacji GitHub; nie raport z wykonanej rekonstrukcji M31.

## 1. Geneza i intencja autora

ANDROMEDA (wcześniej roboczo PARSEC) wynika z zainteresowania autora możliwością odtwarzania i przewidywania stanów odległej materii na podstawie światła, które obserwujemy z opóźnieniem. Projekt ma wykorzystać istniejące badania autora dotyczące reprezentacji materii, jej ewolucji, obliczeń relacyjnych, organizacji chemicznej i potencjalnego powstawania życia.

W tej rozmowie autor zaproponował konkretny eksperyment: spojrzeć na galaktykę Andromedy (M31) i znaleźć możliwie najbardziej złożone skupiska materii przypominające środowisko Układu Słonecznego w skali 500 lat świetlnych. Wielkość badanego regionu ma być parametrem, a nie arbitralną granicą programu badawczego.

Następnie autor wskazał redshift i blueshift jako możliwe narzędzia, ale zaznaczył, że właściwym celem researchu powinno być znalezienie lepszego modelu, jeśli taki da się opracować. Ostatnie istotne wymaganie dotyczy architektury: powiązane projekty mają być submodułami głównego repozytorium i mają być **jednocześnie rozwijane przez nas**, a nie tylko importowane jako gotowe, statyczne biblioteki.

Parafraza nadrzędnej intencji: poszukiwać powtarzalnych ścieżek ewolucji materii i środowisk, w których mogłyby występować warunki analogiczne do naszego otoczenia, poprzez maksymalizację informacji odzyskiwanej z obserwacji astronomicznych.

## 2. Chronologia ustaleń

### Etap A — wybór problemu przestrzennego

- Autor chce analizować M31, zamiast ograniczać badania do pojedynczych podobnych do Słońca gwiazd.
- Powstała nazwa robocza **SOL-500**: sygnatura otoczenia Słońca o promieniu 500 ly (około 153,3 pc).
- Zasugerowano wieloskalowy model SOL-R, w którym promień, położenie, epoka i charakterystyka środowiska są parametrami.
- Ustalono, że skład, organizacja i historia materii są ważniejsze niż samo skupienie dużej masy.
- Wskazano pierścienie M31, obszary między pierścieniami i NGC 206 jako kandydatów do pierwszej analizy, a nie jako odkryte analogi SOL-500.

### Etap B — problem rekonstrukcji

- Autor zasugerował wykorzystanie redshiftu i blueshiftu.
- Rozmowa przesunęła punkt ciężkości: najważniejsze nie jest samo zastosowanie Dopplera, lecz porównanie i opracowanie lepszego modelu rekonstrukcji.
- Powstała propozycja AMRM — Adaptive Matter Reconstruction Model.
- Ustalono konieczność łączenia niezależnych obserwabli, modelu dynamiki i niepewności.
- Zaproponowano serię konkurencyjnych modeli M0–M8 oraz testy na wspólnych danych.

### Etap C — czas i walidacja

- Obserwacja galaktyki nie przedstawia wszystkich jej regionów w jednej epoce emisji.
- Zaproponowano synchronizację czasową po rekonstrukcji obserwowanego stożka świetlnego, z jawnie określoną ramą i horyzontem prognozy.
- SOL-500 ma stać się poligonem walidacyjnym dzięki metodzie Synthetic Observer: wirtualnemu obserwowaniu znanego otoczenia z odległości M31.
- Wskazano konieczność raportowania nieidentyfikowalnych parametrów, wyników negatywnych i zakresu błędu.

### Etap D — współdzielony rozwój projektów

- Autor zażądał kompleksowego podsumowania i listy submodułów, które mają być rozwijane równolegle.
- Sprawdzono publiczne repozytoria konta clickbytes przez konektor GitHub; odczytano wybrane README oraz dokumenty statusowe.
- Ustalono faktyczną pisownię NICEIL i istniejące powiązanie MATTER → NOVA.
- Odkryto istotny projekt BABE, którego zadeklarowany zakres obejmuje wieloskalową ewolucję materii.
- Nie potwierdzono repozytoriów ANDROMEDA, GENESIS i PARSEC pod tymi nazwami. Nie wolno utożsamiać BABE z GENESIS bez potwierdzenia autora.
- Powstał odrębny plik `ANDROMEDA_MASTER_RESEARCH.md`. Nie dokonano zmian na GitHubie.

## 3. SOL-R — od pojedynczej gwiazdy do środowiska

Otoczenie Słońca traktujemy jako empiryczny wzorzec populacji i struktury materii, a nie jako idealne lub jedyne możliwe środowisko dla życia. Dla R = 500 ly objętość sfery wynosi około 524 mln ly³. W M31 jej odpowiednik obserwacyjny stanowi projekcja o nieznanej głębokości, a nie automatycznie identyczna sfera 3D.

Proponowane warstwy charakterystyki: populacje gwiazd, masy, gęstości, wiek i metaliczność; historia formowania gwiazd; wodór atomowy i molekularny; pył i obłoki; temperatura; fazy gazu i plazmy; pola magnetyczne; prędkości i turbulencje; promieniowanie UV/X; historia supernowych; abundancje pierwiastków i stosunki C/O, Mg/Si, Fe/Si, o ile dane na to pozwalają. Obserwacje gazu nie powinny być traktowane jako bezpośredni pomiar składu planet.

Local Bubble zaproponowano jako przykład struktury wynikającej ze sprzężenia zwrotnego wcześniejszych supernowych i powstawania gwiazd. Jest potencjalną sygnaturą historii środowiska, nie koniecznym warunkiem życia. Otoczenie współczesnego Słońca nie musi być takie samo jak miejsce jego narodzin; migracja i ewolucja galaktyczna wymagają rozdzielenia tych wzorców.

Przykładowe promienie: 10, 50, 100, 250, 500, 1000, 2000 i 5000 ly. Na mniejszych skalach M31 może nie zapewniać dostatecznej informacji do wiarygodnej rekonstrukcji. Badanie wieloskalowe pozwala sprawdzić, czy podobieństwo utrzymuje się także poza lokalnym regionem.

### Wskaźniki robocze

- **MCI (Matter Complexity Index):** złożoność i organizacja wielofazowej materii, a nie sama masa lub entropia.
- **SSI (Solar Similarity Index):** podobieństwo rozkładów i cech środowiska do SOL-R.
- **ESI (Environmental Stability Index):** trwałość warunków oraz historia i intensywność zakłóceń.

W rozmowie zasugerowano normalizację do [0,1] i ważoną sumę P = w1*MCI + w2*SSI + w3*ESI. Są to propozycje, nie skalibrowane miary. Wagi, definicje, korelacje i brakujące dane wymagają testów. Ranking demonstracyjny regionów przedstawiony wcześniej był oparty na liczbach syntetycznych, nie na pomiarach M31. Nie wolno go cytować jako wyniku naukowego.

## 4. Dlaczego Andromeda i jakie regiony badać

M31 jest pierwszą galaktyką testową ze względu na dostępność obserwacji gwiazd, pyłu, gazu i kinematyki. W rozmowie przyjęto orientacyjnie odległość 2,54 mln ly, nachylenie dysku 77°, heliocentryczną prędkość systemową ok. −300 km/s i prędkość rotacji dysku rzędu 230–275 km/s. Wartości wymagają przypisania do właściwych źródeł, ram odniesienia i wersji modeli.

Przy tej odległości średnica obszaru o promieniu 500 ly zajmuje około 81 sekund łuku przed uwzględnieniem projekcji. Rozdzielczość kątowa nie oznacza jednak, że znamy głębokość obszaru ani wszystkie znajdujące się w nim gwiazdy.

Priorytetowe obszary do porównania:

| Region | Uzasadnienie |
|---|---|
| Pierścień 10 kpc i jego granice | Gaz, pył, młode i starsze populacje, bogata historia formowania gwiazd |
| Obszary między pierścieniami | Możliwe spokojniejsze środowiska dojrzałych populacji |
| Pierścienie 5 i 15 kpc | Kontrasty gęstości, składu i historii |
| NGC 206 | Kontrola młodego, intensywnie ewoluującego środowiska |
| Centrum M31 | Kontrola o odmiennym środowisku dynamicznym |

Żaden z tych obszarów nie został w rozmowie zweryfikowany jako analog SOL-500. Dla idealizowanego dysku o promieniu 20 kpc rozważono około 13,3 tys. kwadratowych komórek o boku 1000 ly, następnie selekcję 100 kandydatów i szczegółowe badanie 10. To parametry proponowanego eksperymentu, nie uzyskane wyniki.

### Dane wyjściowe

Gaia i lokalne mapy pyłu 3D do zbudowania wzorca MW; PHAT i PHAST do populacji gwiazd M31; HI 21 cm, CO, HELGA/Herschel do gazu i pyłu; GALEX i spektroskopia HII do promieniowania i chemii. W rozmowie odwołano się do wcześniejszych badań dzielących M31 na regiony około 100 × 100 pc. Przed wykorzystaniem należy zweryfikować konkretne publikacje, wydania katalogów, pokrycie, licencje, rozdzielczość i selekcję.

Punkty startowe: [Gaia Archive](https://gea.esac.esa.int/archive/), [MAST](https://mast.stsci.edu/), [Edenhofer et al. — mapa pyłu](https://doi.org/10.1051/0004-6361/202347628), [3D-Barolo](https://editeodoro.github.io/Bbarolo/). Nie pobrano jeszcze rzeczywistych zbiorów danych do rekonstrukcji.

## 5. Doppler i lepszy model

Redshift/blueshift umożliwiają pomiar ruchu radialnego: z_spectral = (λ_obs − λ_rest)/λ_rest, a dla małych prędkości v_rad ≈ c*z_spectral. Konieczne są korekty ruchu obserwatora i całej galaktyki, odpowiednia rama odniesienia i dopasowanie linii.

Kluczowa trudność: identyczna prędkość radialna nie oznacza identycznej odległości. Nie można odzyskać pełnej pozycji 3D z samego widma. M31 jest lokalną galaktyką, dla której proste wykorzystanie prawa Hubble'a do wyznaczania głębokości struktur byłoby błędne.

Dodatkowe obserwable: poszerzenie linii (temperatura i turbulencje), absorpcja i ekstynkcja (materia po drodze światła), linie i stosunki linii emisyjnych (skład i warunki wzbudzenia), polaryzacja, efekt Zeemana, rotacja Faradaya, fotometria populacji, geometria i dynamika grawitacyjna. Nie wszystkie są dostępne w potrzebnej skali ani mierzą bezpośrednio wszystkie interesujące wielkości.

PPV (position-position-velocity) nie jest PPP (position-position-position). Tomografia kinematyczna i modele tilted-ring stanowią konkurencyjne punkty odniesienia, nie dowód unikalności rekonstrukcji.

## 6. AMRM — proponowana rodzina modeli

Stan ukryty materii M(x,y,z,t) zawiera gęstość, temperaturę, ruch, skład, pola i inne jawnie określone wielkości. Obserwacje opisuje operator H: O = H(M) + ε. Operator musi uwzględniać transport promieniowania, stożek świetlny, projekcję, instrument, maski i szum.

Model probabilistyczny: P(M|O) ∝ P(O|M)P(M). Wynikiem nie ma być jedna arbitralna konfiguracja 3D, lecz rozkład konfiguracji dopuszczonych przez dane i założenia fizyczne.

Proponowana drabina porównań:

| Model | Zakres |
|---|---|
| M0 | Doppler jako baseline |
| M1 | Model rotacji i kinematyki galaktyki |
| M2 | Tomografia kinematyczna / geometria probabilistyczna |
| M3 | Dodatkowa ekstynkcja i absorpcja |
| M4 | Wielopasmowa rekonstrukcja chemiczna |
| M5 | Hierarchiczna rekonstrukcja przestrzenna |
| M6 | Korekta stożka świetlnego i synchronizacja czasowa |
| M7 | Ewolucja stanu według modeli fizycznych |
| M8 | Adaptacyjny model hybrydowy |

Każdy model ma konkurować na jednakowych danych z jasno określonymi metrykami. Większa złożoność nie oznacza lepszego wyniku. Research może wykazać, że niektóre rozszerzenia nie mają praktycznej wartości albo że głębokość regionu jest nieidentyfikowalna.

## 7. Synchronizacja czasowa i granice predykcji

W przybliżeniu t_em = t_obs − D/c. Dla dysku o promieniu 20 kpc, nachyleniu 77°, różnica epok emisji przeciwległych krańców wzdłuż osi małej wynosi około 127 tys. lat. Dla sfery SOL-500 jej przeciwległe krańce różni maksymalnie około 1000 lat czasu propagacji. Przeniesienie rekonstrukcji M31 do naszej epoki wymagałoby przewidywania ponad 2,5 mln lat ewolucji, co jest zadaniem odmiennym od korekty względnej wewnątrz dysku.

Rozdzielamy czas emisji, czas obserwacji, wspólną epokę w zadanej ramie i wiek populacji. Stan późniejszy od obserwowanego jest predykcją modelową, nie nową obserwacją. Nie można odzyskać informacji, która nie dotarła do obserwatora, ani przewidzieć szczegółowych zdarzeń stochastycznych bez niepewności. Dla powolnych zmian korekta czasowa może być praktycznie nieistotna — trzeba to sprawdzić.

## 8. Synthetic Observer — pierwszy eksperyment walidacyjny

1. Zbudować referencyjny model lokalnego otoczenia Słońca, z uwzględnieniem jego własnych luk obserwacyjnych.
2. Wytworzyć syntetyczne obserwacje tego środowiska z dystansu M31, z ograniczeniami PSF/LSF, czułości, selekcji, ekstynkcji, crowdingu i nachylenia.
3. Przeprowadzić rekonstrukcje M0–M8 bez dostępu do stanu referencyjnego podczas dopasowania.
4. Porównać odzyskane masy, rozkłady wieku, prędkości, cechy przestrzenne, chemiczne oraz klasyfikację środowiska.
5. Włączyć negatywne kontrole (różne struktury o identycznym PPV, brakujące linie, błędne priory) oraz holdouty z innych regionów MW i niezależnych symulacji.
6. Zmierzyć błąd, bias, pokrycie przedziałów wiarygodności, kalibrację, skuteczność rankingu i koszt obliczeń. Kryteria ustalić przed testem.
7. Dopiero po walidacji skanować M31; publikować zakres identyfikowalności i niepewność, nawet gdy nie uda się odzyskać pożądanych cech.

Należy unikać inverse crime: generator danych testowych nie powinien być tylko identycznym operatorem używanym przez solver. To ważne szczególnie dla wiarygodnego stwierdzenia przewagi nad istniejącymi metodami.

## 9. Audyt GitHub — wynik rozmowy

Sprawdzenie z 6 grudnia 2026 r. przez konektor GitHub ujawniło 20 publicznych repozytoriów konta [clickbytes](https://github.com/clickbytes). Poniższe statusy pochodzą z metadanych i odczytanej dokumentacji; nie wykonano niezależnego audytu kodu, benchmarków ani replikacji eksperymentów.

| Repozytorium (potwierdzony adres) | Stan odczytany w rozmowie | Proponowany wkład |
|---|---|---|
| [MATTER](https://github.com/clickbytes/MATTER) | v0.21.0; kontekstowa reprezentacja relacji, redukcje między skalami | Podstawowy format stanu materii i obserwabli |
| [NOVA](https://github.com/clickbytes/NOVA) | v0.2.0; REL/REL-ASM/VM; ograniczona zgodność C17 i ASM | Relacyjny silnik eksperymentalny |
| [NOVA-X](https://github.com/clickbytes/NOVA-X) | 6/12 etapów implementacji i akceptacji; brak niezależnie wykazanej przewagi wydajności | Redukcja i koszt obliczeń, adaptacyjne reprezentacje |
| [BABE](https://github.com/clickbytes/BABE) | Instrument wieloskalowej ewolucji populacji materii oraz osobne hipotezy kosmologiczne; część twierdzeń obalona | Symulacje wybranych procesów i przejść między skalami |
| [NICEIL](https://github.com/clickbytes/NICEIL) | v0.3.0; badania konfiguracji jądrowych i modeli stabilności | Opcjonalne modele składu i stabilności pierwiastków |
| [time-matters](https://github.com/clickbytes/time-matters) | v0.10.66; HRCM, program badawczy niepotwierdzony jako teoria | Opcjonalne testy modeli czasu; nie zastępuje standardowej fizyki |
| [origins-of-organization](https://github.com/clickbytes/origins-of-organization) | v0.8.0; transport, chemia, organizacja sieci i przedziały materii | Badanie późniejszych etapów organizacji chemicznej |
| [fate-of-carbon](https://github.com/clickbytes/fate-of-carbon) | Kompendium dróg przemian związków węgla | Warstwa chemiczna i jawna klasyfikacja dowodów |
| [recurrent-abiogenesis](https://github.com/clickbytes/recurrent-abiogenesis) | v5.208; brak zaobserwowanego niezależnego początku i pomiaru częstości | Kontekst warunków powstawania życia, nie kalibracja jego prawdopodobieństwa |
| [lifeform-wannabies](https://github.com/clickbytes/lifeform-wannabies) | Prace wstrzymane 3 grudnia; osobna kolejka wznowienia | Opcjonalne eksperymenty chemiczno-biologiczne |
| [SENSILICA](https://github.com/clickbytes/SENSILICA) | v0.21.0; architektury sensoryczne i przetwarzanie sygnałów | Opcjonalne badania przetwarzania danych obserwacyjnych |
| [research-boilerplate](https://github.com/clickbytes/research-boilerplate) | v0.1.0; formalne rekordy researchu | Szablon i standard metodologiczny, nie silnik fizyczny |
| [GERG](https://github.com/clickbytes/GERG) | Nowe, puste repozytorium; przeznaczenie niepotwierdzone | Bez przypisanej roli do czasu uzyskania dokumentacji |

Pozostałe publiczne repozytoria zwrócone w audycie: `time-matters-paradox-studies`, `recurrent-abiogenesis-supplement`, `half-life-3`, `half-life-3-demo`, `RELIVE`, `UUL`, `clickbytes`. Nie stanowią obecnie uzasadnionych bezpośrednich zależności ANDROMEDY. RELIVE jest aktualnie projektem utrzymania i inicjalizacji sprzętu, nie projektem astrofizycznym.

ANDROMEDA, PARSEC i GENESIS zwróciły 404 podczas zapytań o repozytoria. Nie można stwierdzić, czy nie istnieją, czy są niedostępne pod sprawdzonymi adresami. Istniejące `MATTER/.gitmodules` wskazuje `vendor/NOVA` na https://github.com/clickbytes/NOVA.git. NOVA-X posiada według README wybrany snapshot upstream NOVA, nie pełne natywne powiązanie fork. Przed integracją trzeba uzgodnić kompatybilność wersji i nie dublować niekontrolowanie zależności.

## 10. Architektura współrozwoju

```mermaid
graph TD
  A[ANDROMEDA] --> B[MATTER]
  B --> C[NOVA]
  A --> D[BABE]
  A --> E[NICEIL]
  A --> F[NOVA-X]
  A --> G[time-matters]
  A --> H[origins-of-organization]
  A --> I[fate-of-carbon]
  A --> J[recurrent-abiogenesis]
  H -.-> K[lifeform-wannabies]
  A -.-> L[SENSILICA]
  M[research-boilerplate] -.-> A
```

Diagram jest proponowanym podziałem odpowiedzialności, nie istniejącą konfiguracją `.gitmodules`. Najpierw uruchamiamy niezależny model referencyjny i adapter MATTER; następnie dołączamy sprawdzone funkcje pozostałych repozytoriów etapami. Projekty spekulatywne, chemiczne i optymalizacyjne nie mogą blokować podstawowej rekonstrukcji. Nie importujemy niezweryfikowanej hipotezy kosmologicznej jako faktu fizycznego.

Współrozwój oznacza, że ANDROMEDA generuje rzeczywiste wymagania dla submodułów. Gdy brakuje możliwości reprezentacji konkretnego stanu, otwieramy zadanie w MATTER, implementujemy i testujemy tam zmianę, a dopiero później aktualizujemy przypięty commit w ANDROMEDZIE. Analogicznie działamy dla BABE, NICEIL, NOVA i innych zależności. Nie kopiujemy bez potrzeby kodu, nie tworzymy zależności cyklicznych, nie uzależniamy od niezapisanych zmian w lokalnym checkout. Każdy projekt zachowuje własną roadmapę, testy, wydania oraz historię wyników.

ANDROMEDA powinna zawierać warstwy SPECTRAL, TOMOGRAPHY, TIMELINE, OBSERVER, AMRM, SOL500 (lub SOL-R), COMPLEXITY i ATLAS jako moduły wewnętrzne, o ile nie ma uzasadnienia wydzielenia ich do niezależnego repozytorium. Nie mylić tych nazw z już istniejącymi repozytoriami.

## 11. Kierunek implementacji i reguły researchu

Preferencje techniczne autora wynikające z wcześniejszego kontekstu projektu: 16-rdzeniowa stacja robocza, 128 GB RAM, RTX 3070 Ti; maksymalizacja wydajności przez C/C++, CUDA, SIMD i ewentualnie ASM/PTX tam, gdzie pomiary uzasadniają koszt. Referencyjny solver CPU oraz prototypy naukowe mogą poprzedzać optymalizację. Wydajność musi być mierzona przy zachowaniu tego samego kontraktu błędu, a nie porównywana na różnych zadaniach.

Standard `research-boilerplate` wymaga osobnych rekordów claims, questions, decisions, sources, tasks i iterations. Dowody są dopisywane, identyfikatory nie są powtórnie używane, twierdzenie nie jest przeredagowywane w celu uzyskania lepszego statusu. Przed iteracją zapisuje się przewidywanie, kryterium falsyfikacji i sposób pomiaru. Wynik obalający również zostaje zachowany. Procent realizacji roadmapy powinien być raportowany osobno dla implementacji i walidacji, bez utożsamiania testów akceptacyjnych z niezależną replikacją.

## 12. Co jest ustalone, a co dopiero proponowane

**Ustalone przez autora:** badanie M31; poszukiwanie złożonych środowisk podobnych do naszego otoczenia; skala 500 ly jako parametr; redshift/blueshift jako potencjalne narzędzia, z otwartym celem znalezienia lepszego modelu; wspólny aktywny rozwój submodułów; potrzeba kompletnego przekazywalnego kontekstu w MD.

**Propozycje asystenta do sprawdzenia:** nazwy SOL-500/SOL-R i AMRM, indeksy MCI/SSI/ESI, modele M0–M8, Synthetic Observer, konkretne regiony startowe, hierarchia integracji, liczba komórek i kandydatów, architektura modułów i roadmapa. Nie zostały zwalidowane przez eksperyment ani zatwierdzone jako jedyne możliwe rozwiązania.

**Potwierdzone technicznie w rozmowie:** lista publicznych repozytoriów, dokumentowane wersje wybranych projektów, prawidłowa pisownia NICEIL, zależność MATTER → NOVA, istnienie i kierunek BABE, brak dostępu pod sprawdzonymi adresami ANDROMEDA/PARSEC/GENESIS. Nie weryfikowano niezależnie wyników naukowych tych repozytoriów.

**Nie wykonano:** pobrania katalogów astronomicznych, implementacji AMRM, budowy SOL-500, rekonstrukcji regionów M31, rankingu empirycznego, pomiarów wydajności ani zmian w repozytoriach. Nie wykazano możliwości wykrycia życia, planetarnych atmosfer O₂/O₃ ani indywidualnych układów planetarnych w M31. Linie [O III] i [O II] dotyczą jonów tlenu, nie tlenu molekularnego.

## 13. Handoff dla następnego agenta

Przeczytaj ten dokument i `ANDROMEDA_MASTER_RESEARCH.md`. Nie rozpoczynaj od budowy wielkiego symulatora. Najpierw sprawdź stan i adres głównego repozytorium oraz aktualne wersje submodułów, zidentyfikuj minimalną testowalną hipotezę i zapisz ją w konwencji research-boilerplate. Przeprowadź przegląd literatury oraz katalogów danych, ze szczególnym uwzględnieniem rozdzielczości i degeneracji PPV/PPP. Przygotuj minimalny generator syntetycznych obserwacji i klasyczny baseline, a następnie benchmark z negatywnymi kontrolami. Rozszerzenia realizuj tylko wtedy, gdy ich wkład można zweryfikować. Przekazuj uzasadnione zadania do odpowiednich niezależnych repozytoriów i aktualizuj przypięte submoduły po testach. Nie przyjmuj, że projekt ma koniecznie wykazać pozytywny wynik.

Nadrzędna definicja sukcesu: uzyskać wiarygodnie zmierzoną granicę informacji, którą da się odzyskać o materii z obserwacji astronomicznych, oraz poprawić ją względem silnych metod referencyjnych tam, gdzie jest to możliwe. Pierwsze zastosowanie: wieloskalowe wyszukiwanie analogicznych środowisk SOL-R w M31, z niepewnością i udokumentowaną historią ewolucyjną. Zastosowania astrobiologiczne są następnym etapem i nie mogą zastąpić podstawowej walidacji fizycznej.
