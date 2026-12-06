# ANDROMEDA — Master Research Specification

Data: 2026-12-06. Status: propozycja programu badawczego i architektury, nie wynik zwalidowanego eksperymentu. Dokument stanowi podsumowanie ustaleń rozmowy i audytu publicznych repozytoriów clickbytes przez GitHub. Nie wprowadzono zmian do repozytoriów.

## 1. Misja i zakres

ANDROMEDA (wcześniej roboczo PARSEC) ma badać, jak wiele informacji o przestrzennym, chemicznym, dynamicznym i czasowym stanie materii można odzyskać z ograniczonych obserwacji astronomicznych. Pierwszym poligonem jest M31. Pierwszym wzorcem jest SOL-500: otoczenie Słońca w promieniu 500 lat świetlnych (153,3 pc). Promień, położenie, epoka i definicja środowiska są parametrami. Nie ograniczamy projektu do wykrywania analogów Słońca ani do poszukiwania życia. Badamy środowiska, ich złożoność i powtarzalność ścieżek ewolucji materii.

Głównym zadaniem naukowym jest porównanie konkurencyjnych metod rekonstrukcji i znalezienie metody lub kombinacji metod o największej zwalidowanej wartości informacyjnej. Redshift/blueshift to baseline, nie przesądzony mechanizm docelowy. Nie zakładamy nowej fizyki, możliwości dokładnego odtworzenia pojedynczych planet M31 ani obserwowania przyszłości.

## 2. Pytania i falsyfikowalne hipotezy

- H1: połączenie kinematyki, fotometrii, widm i ekstynkcji może poprawić rekonstrukcję wybranych obserwabli względem dopplerowskiego modelu odniesienia, przy jednakowej jakości i dostępności danych.
- H2: można odzyskać statystyczne podobieństwo środowisk SOL-R po uwzględnieniu funkcji selekcji instrumentu; nie musi to oznaczać odzyskania każdej gwiazdy.
- H3: synchronizacja stożka świetlnego poprawia predykcję pewnych szybko zmiennych obserwabli względem modelu bez synchronizacji; dla populacji ewoluujących w skali Gyr efekt może być zaniedbywalny.
- H4: modele adaptacyjne mogą obniżyć koszt obliczeń przy zachowaniu ustalonego kontraktu błędu i skalibrowanej niepewności.
- H5: sygnatury środowisk mogą dostarczyć informacji o warunkach sprzyjających organizacji chemicznej, ale nie są dowodem życia ani pomiarem prawdopodobieństwa abiogenezy bez niezależnej kalibracji.

Każdą hipotezę rozbić na claims, questions, decisions, tasks, sources, iterations zgodnie z research-boilerplate. Przed testem zamrozić zbiór testowy, metrykę, próg poprawy i kontrolę negatywną. Brak przewagi, brak identyfikowalności lub niepoprawne pokrycie przedziałów muszą zostać zapisane jako wynik negatywny, a nie usunięte. Nie zakładać oryginalności bez audytu literatury.

## 3. SOL-R: wzorzec środowiska

SOL-500 jest sferą o promieniu 500 ly wokół Słońca; obserwacyjny odpowiednik w M31 to projekcja o nieznanej głębokości, a nie automatycznie taka sama sfera. Testować R = 10, 50, 100, 250, 500, 1000, 2000, 5000 ly zależnie od dostępnej rozdzielczości. Używać zarówno bieżącego otoczenia Słońca, jak i niepewnego modelu jego środowiska narodzin. Migracja radialna i zmienność otoczenia oznaczają, że te dwa wzorce nie są tożsame.

Warstwy: gęstość i masa gwiazd, funkcja mas, wiek i metaliczność, historia formowania gwiazd, binarność o ile mierzalna, HI/H2, pył, obłoki, gorąca plazma, temperatura, pola magnetyczne, UV/X, ślady supernowych, dyspersja prędkości, struktura przestrzenna, abundancje C/O, Mg/Si, Fe/Si o ile dostępne. Rozróżniać abundance gazu od składu gwiazd/planet. Local Bubble jest osobnym wzorcem geometrii i historii sprzężenia zwrotnego, a nie warunkiem życia. Uwzględniać maski i niepewność każdej cechy.

Złożoność nie oznacza po prostu masy, gęstości, metaliczności ani entropii. MCI (Matter Complexity Index), SSI (Solar Similarity Index), ESI (Environmental Stability Index) to robocze, niezależne rodziny metryk, nie gotowe miary fizyczne. MCI bada zróżnicowanie faz i przestrzenną organizację w wielu skalach, SSI porównuje wektory cech i rozkłady SOL-R, ESI bada historię zakłóceń oraz czas utrzymania odpowiednich warunków. Raportować każdy indeks, jego błędy i pokrycie danych osobno; łączny ranking tylko jako jawny scenariusz wag, z analizą wrażliwości i bez karania brakujących pomiarów jak zera. Rozważyć odległość Mahalanobisa, Wassersteina, wieloskalową korelację i posterior predictive checks. Normalizować na rozdzielczość i selekcję. Nie utożsamiać podobieństwa do Słońca z habitability.

## 4. M31 i model obserwacyjny

M31: odległość ok. 2,54 mln ly, nachylenie dysku ok. 77 stopni, prędkość systemowa heliocentryczna ok. -300 km/s. Są to orientacyjne wartości do weryfikacji w źródłach i zależne od przyjętej ramy. Obszar SOL-500 ma w M31 średnicę kątową ok. 81 arcsec przed deprojekcją. Dysk o promieniu 20 kpc można roboczo podzielić na ~13 370 kwadratowych komórek o boku 1000 ly; pokrycie realnymi danymi będzie niepełne. Skanować pierścienie 5, 10, 15 kpc, ich granice, obszary między pierścieniami, NGC 206 i centrum jako kontrolę. Żaden nie jest potwierdzonym analogiem SOL-500. Ranking 100, następnie 10 regionów to proponowana strategia, nie wynik.

Dane: Gaia (https://gea.esac.esa.int/archive/), lokalne mapy pyłu 3D (Edenhofer et al., https://doi.org/10.1051/0004-6361/202347628), PHAT i PHAST (Hubble, MAST https://mast.stsci.edu/), mapy HI 21 cm, CO (IRAM/CARMA), HELGA/Herschel, GALEX UV, spektroskopia HII i gwiazd, mapy ekstynkcji. Zbadać licencje, footprint, PSF, LSF, kalibrację, odległości, wersję, jednostki i selekcję. Nie pobrano ani nie zweryfikowano tu kompletnych katalogów; to kolejka researchu. Optyczne linie [O III] i [O II] mierzą zjonizowany tlen, nie O2 atmosferyczny. O2/O3 nie są realistycznym bezpośrednim wskaźnikiem biosfer pojedynczych planet M31 przy obecnej koncepcji.

## 5. Adaptive Matter Reconstruction Model (AMRM)

Stan ukryty M(x,y,z,t) = {gęstość, temperatura, prędkość, skład, pole magnetyczne, populacje, ...}. Operator obserwacyjny H uwzględnia transport promieniowania, stożek świetlny, projekcję, PSF/LSF, maski, tło, szum i selekcję: O = H(M) + epsilon. Wnioskowanie P(M|O) ∝ P(O|M) P(M). Nie jedna arbitralna mapa 3D, lecz ensemble i rozkłady prawdopodobieństwa. Współrzędne przestrzeni i czas muszą mieć jawnie określoną ramę. Wykorzystywać fizykę standardową jako bazę.

z_spectral = (lambda_obs - lambda_rest)/lambda_rest. W granicy niskich prędkości v_rad ≈ cz_spectral po korektach obserwatora i źródła. Nie mylić z pozycją wzdłuż linii widzenia; lokalna M31 nie nadaje się do wyznaczania odległości z prostego prawa Hubble'a. Korekty barycentryczne i systemowe, model rotacji, prędkości nietypowe, turbulencja, blendy linii, termiczne/instrumentalne poszerzenie. W razie potrzeby stosować relatywistyczny Doppler, grawitacyjne i kosmologiczne przesunięcie z właściwą ramą.

PPV (position-position-velocity) to nie PPP (trzy współrzędne przestrzenne). Łączenie niezależnych informacji może zmniejszać degeneracje, lecz nie gwarantuje ich usunięcia. Porównywać kinematic tomography, modele tilted-ring i 3D-Barolo (https://editeodoro.github.io/Bbarolo/), transfer promieniowania, absorpcję, polaryzację, Zeeman, Faraday, stosunki linii, fotometrię i priory dynamiki. Zeeman i Faraday dostarczą tylko tych projekcji i całek, które są mierzalne. Niedostępne dane oznaczyć jako brak, nie imputować bez rozkładu błędu.

Modele: M0 Doppler bez 3D; M1 kinematyka dysku; M2 probabilistyczne przypisanie głębokości z priorem geometrii; M3 ekstynkcja/absorpcja; M4 wiele pasm i chemia; M5 hierarchiczne wnioskowanie przestrzenne; M6 stożek świetlny; M7 ewolucja fizyczna; M8 adaptacyjna selekcja metod. To kandydaci, nie automatyczna hierarchia jakości. Każde rozszerzenie wymaga ablacji i porównania z niezależnym baseline.

## 6. Synchronizacja czasowa

W przybliżeniu lokalnym t_em = t_obs - D/c. Dla dysku o promieniu 20 kpc i nachyleniu 77 stopni różnica epok emisji przeciwległych krańców wzdłuż osi małej wynosi ~127 tys. lat. Wewnątrz sfery SOL-500 maksymalna różnica drogi światła wynosi 1000 ly. Najpierw rekonstruować na stożku świetlnym; następnie propagować do wspólnej epoki w wybranej ramie, podając horyzont i niepewność. Prognoza M31 do naszej epoki wymaga około 2,54 mln lat ewolucji; szczegółowe stany stochastyczne nie są identyfikowalne. Nie mieszać czasu emisji, czasu symulacji, wieku gwiazdy i czasu obserwacji. Nie narzucać HRCM ani alternatywnej kosmologii. Hipotezy alternatywne tylko jako jawne konkurencyjne modele z testami rozróżniającymi.

## 7. Synthetic Observer i walidacja

1. Zbudować model referencyjny lokalnych danych 3D i jego niepewność. Gaia także ma ograniczoną kompletność.
2. Wytworzyć katalogi syntetyczne, używając osobnego generatora i niezależnej implementacji operatora obserwacyjnego, by ograniczyć inverse crime.
3. Wirtualnie umieścić SOL-R na dystansie M31 przy wielu nachyleniach, maskach, parametrach szumu i crowdingu.
4. Zrekonstruować stan z ograniczonych danych bez dostępu do truth w czasie dopasowania.
5. Porównać odzyskane masy, wiek, cechy przestrzenne, rozkłady chemiczne, prędkość i klasyfikację środowiska. Kontrole: identyczne PPV z różnymi PPP, różne środowiska o podobnym widmie, brakujące linie, nieprawidłowy prior, zmiana rozdzielczości.
6. Użyć holdoutów innych regionów MW i niezależnych symulacji, aby nie nadmiernie dopasować do SOL-500.
7. Oceniać MAE/RMSE, bias, pokrycie 50/90/95% przedziałów, kalibrację, log-score, precision/recall, ranking i koszt. Wybierać progi przed testem. Gdy nie da się odzyskać cechy, raportować granicę identyfikowalności.
8. Dopiero po testach zastosować do M31. Porównać niezależne warstwy obserwacyjne z predykcją. Wynik może być mapą podobieństwa, a nie pełnym odtworzeniem 3D.

## 8. Audyt naszych publicznych repozytoriów

Źródło: konektor GitHub; odczyt README na gałęziach domyślnych, MATTER/.gitmodules, NOVA-X/STATUS.md i research-boilerplate/AGENTS.md. Stan 2026-12-06; nie przeprowadzono kompilacji, testów ani audytu wszystkich commitów. Publiczna lista zawierała 20 repozytoriów. ANDROMEDA, PARSEC, GENESIS zwróciły 404; nie są zweryfikowanymi adresami do submodułu. GERG istnieje, ale jest pusty i nie ma opisu. Nie przypisujemy go bez decyzji do ANDROMEDY.

| Repozytorium i źródło | Stan deklarowany przez repo | Rola proponowana |
|---|---|---|
| [MATTER](https://github.com/clickbytes/MATTER/blob/main/README.md) | 0.21.0; kontekstowe relacje, redukcje między skalami; istniejący vendor/NOVA | rdzeń modelu danych, jednostki, ramy, pochodzenie i jawna niewiedza |
| [NOVA](https://github.com/clickbytes/NOVA/blob/main/README.md) | 0.2.0; ograniczona zgodność C17/x86-64 ASM | semantyka relacyjna/VM, zależność tranzytywna MATTER |
| [BABE](https://github.com/clickbytes/BABE/blob/main/README.md) | wieloskalowy instrument symulacji populacji materii; część kosmologicznych hipotez obalona; brak potwierdzenia nadrzędnej hipotezy | symulacja stanów i ewolucji; standardowa fizyka jako baseline |
| [NICEIL](https://github.com/clickbytes/NICEIL/blob/main/README.md) | 0.3.0; badania modeli mas jądrowych, niezależna walidacja otwarta | modele jądrowe i granice stabilności, opcjonalny etap chemiczny/stellar |
| [NOVA-X](https://github.com/clickbytes/NOVA-X/blob/main/STATUS.md) | X00–X05 6/12 zaimplementowanych i zaakceptowanych bramek; brak dowodu przewagi ogólnej i brak RTL/ASIC | eksperymentalna optymalizacja; CPU/CUDA pozostają działającym odniesieniem |
| [time-matters](https://github.com/clickbytes/time-matters/blob/main/README.md) | 0.10.66; HRCM program badawczy, nie potwierdzona teoria | opcjonalne porównania modeli czasu; nie zastępuje GR |
| [origins-of-organization](https://github.com/clickbytes/origins-of-organization/blob/main/README.md) | 0.8.0; transport, chemia, przedziały i hipotezy sieci | organizacja chemiczna; walidacja na lokalnych przykładach |
| [fate-of-carbon](https://github.com/clickbytes/fate-of-carbon/blob/main/README.md) | katalog ścieżek przemian węgla z poziomami dowodu | model wiedzy o chemii węgla i warunkach reakcji |
| [recurrent-abiogenesis](https://github.com/clickbytes/recurrent-abiogenesis/blob/main/README.md) | 5.208; brak ustalonego niezależnego początku życia i pomiaru tempa | ograniczenia wnioskowania o życiu, nie estymator szans życia |
| [lifeform-wannabies](https://github.com/clickbytes/lifeform-wannabies/blob/main/README.md) | prace wstrzymane 3 XII 2026 | opcjonalny test organizacji przedbiologicznej; wznowienie nie jest warunkiem projektu |
| [SENSILICA](https://github.com/clickbytes/SENSILICA/blob/main/README.md) | 0.21.0; architektury sensoryczne | odległa opcja dla przetwarzania strumieni danych; nie potrzebna do MVP |
| [research-boilerplate](https://github.com/clickbytes/research-boilerplate/blob/main/AGENTS.md) | 0.1.0; rejestry i walidator | szablon i standard metodologiczny, nie biblioteka runtime |

Pozostałe publiczne: clickbytes (indeks portfolio), RELIVE (firmware i utrzymanie sprzętu), UUL (puste), GERG (puste), half-life-3, half-life-3-demo, time-matters-paradox-studies, recurrent-abiogenesis-supplement. Nie dodawać ich do głównego repo bez konkretnego kontraktu potrzebnego eksperymentowi. SENSILICA pozostaje kandydatem, nie zależnością pierwszego wydania. Pisownia kanoniczna to NICEIL, nie NICENEIL.

## 9. Polityka aktywnie rozwijanych submodułów

Wszystkie projekty przyjęte jako submoduły są utrzymywane niezależnie, a ANDROMEDA dostarcza im nowe problemy testowe, benchmarki, zgłoszenia i poprawki upstream. Nie kopiować kodu i nie zamrażać go na zawsze. Jednocześnie Git zapisuje konkretny commit, nie ruchomy HEAD, co umożliwia reprodukcję. Główna gałąź ANDROMEDA ma przechodzić testy integracji na przypiętych wersjach. Aktualizacja gitlinka dopiero po przetestowaniu; historia negatywna zachowana. Dodatkowe profile eksperymentalne mogą używać najnowszych wersji, z własnym manifestem. Brak licencji lub niezgodność licencji to blokada dystrybucji do wyjaśnienia.

Proponowane zależności bezpośrednie: MATTER i BABE (profile core/data i evolution), NICEIL (nuclear), NOVA-X (compute), time-matters (time-research), origins-of-organization, fate-of-carbon, recurrent-abiogenesis (chemistry/bio-research). LIFE i SENSILICA dopiero po zatwierdzeniu konkretnego eksperymentu. NOVA już jest submodułem MATTER pod vendor/NOVA; korzystać z jednej wersji w danym procesie i nie dodawać drugiego egzemplarza do runtime bez potrzeby. NOVA-X ma oddzielny snapshot upstream NOVA, nie jest formalnym forkiem; rozdzielić jego eksperymentalne ABI od stabilnego REL. research-boilerplate stosować jako szablon z zanotowanym commitem, a nie na siłę jako submoduł wykonawczy.

Przykładowe polecenia po utworzeniu i inicjalizacji nadrzędnego repo (nie wykonano):

```sh
git submodule add https://github.com/clickbytes/MATTER.git modules/MATTER
git submodule add https://github.com/clickbytes/BABE.git modules/BABE
git submodule add https://github.com/clickbytes/NICEIL.git modules/NICEIL
git submodule add https://github.com/clickbytes/NOVA-X.git modules/NOVA-X
git submodule add https://github.com/clickbytes/time-matters.git modules/time-matters
git submodule add https://github.com/clickbytes/origins-of-organization.git modules/origins-of-organization
git submodule add https://github.com/clickbytes/fate-of-carbon.git modules/fate-of-carbon
git submodule add https://github.com/clickbytes/recurrent-abiogenesis.git modules/recurrent-abiogenesis
git submodule update --init --recursive
```

Rozwój: eksperyment ANDROMEDA → zidentyfikowany brak → issue w odpowiednim upstream → osobna gałąź i test → merge upstream zgodnie z regułami repo → test integracji ANDROMEDA → aktualizacja gitlinka i manifestu → release z dowodem. Nie naprawiać upstream przez trwałe lokalne patche w ANDROMEDA. Nie przenosić spekulatywnych twierdzeń do innych projektów jako faktów. Każdy projekt zachowuje własne pytania, wersjonowanie i falsyfikatory.

## 10. Struktura nadrzędnego repo (propozycja)

```text
ANDROMEDA/
  README.md                 # generowany indeks research-boilerplate
  AGENTS.md
  HYPOTHESIS.md
  ROADMAP.md
  STATUS.md
  ANDROMEDA_MASTER_RESEARCH.md
  .gitmodules
  claims/ questions/ decisions/ sources/ tasks/ iterations/
  docs/                     # architektura, kontrakty, geometria, metryki
  modules/                  # własne repozytoria jako gitlinks
  adapters/                 # kontrakty integracji bez duplikacji upstream
  src/
    spectral/               # widma, kalibracje
    tomography/             # PPV -> ensemble PPP
    timeline/               # stożek świetlny i synchronizacja
    observer/               # forward model instrumentu
    amrm/                   # inwersja i wybór modelu
    complexity/             # MCI/SSI/ESI
    atlas/                  # mapa, eksport, query
  experiments/              # prerejestracja i konfiguracje
  tests/                    # oracle, negative controls, integracja
  data/                     # manifesty i małe fixtures, nie wielkie katalogi
  results/                  # raporty, hash artefaktów i metryki
  tools/                    # build/validate/reproduce
  build/                    # generowane brief i raporty
```

```mermaid
flowchart TD
  A[Gaia + PHAT/PHAST + gaz + pył + widma] --> B[Operator obserwacyjny]
  C[SOL-R truth + uncertainty] --> B
  B --> D[AMRM: konkurencyjne modele]
  M[MATTER] --> D
  N[NOVA: zależność MATTER] --> M
  D --> V[Walidacja i atlas]
  E[BABE] --> D
  F[NICEIL] -.-> E
  T[time-matters: eksperymenty] -.-> D
  X[NOVA-X] -.-> D
  V --> H[MCI / SSI / ESI]
  H --> O[Origins of Organization + Fate of Carbon]
  O --> L[Recurrent Abiogenesis: granice interpretacji]
  V --> U[Nowe benchmarki i zadania upstream]
  U -.-> M
  U -.-> E
  U -.-> X
```

## 11. Kontrakty, wydajność i dane

Każdy rekord: identyfikator regionu, pozycja/ramy (ICRS, galaktyczne, model dysku M31), epoka, promień, jednostki, obserwabla, wartość lub rozkład, niepewność/kowariancja, maska, status measured/inferred/simulated/unknown, pochodzenie danych, instrument i hash wersji. Brak ≠ 0. Oddzielić typy linii widmowych, gazy, jony, cząsteczki i modele populacyjne. Format wejściowy FITS/WCS, tabele Parquet lub HDF5/Zarr w zależności od benchmarku, manifesty i sumy kontrolne; duże dane poza Git. Interfejsy adapterów wersjonowane, małe fixture testowe, CPU oracle i testy zgodności.

Stacja referencyjna użytkownika: 16 rdzeni, 128 GB RAM, RTX 3070 Ti. Python dla researchu, orkiestracji i niezależnych oracle; C/C++ dla gorących ścieżek, SIMD/OpenMP, CUDA dla kostek widmowych i transferu obliczeniowego. Użyć chunkingu, SoA, przetwarzania strumieniowego, ograniczenia VRAM i profilowania. ASM/PTX dopiero dla realnie zmierzonych wąskich gardeł, z porównaniem kompilatora i pełnym kosztem transferu. Nie obiecywać przyspieszenia bez testu; NOVA-X musi zachować semantykę i kontrakt błędu. Tryb bez GPU pozostaje reprodukowalny.

## 12. Roadmap i bramki akceptacyjne

Każdy etap ma wagę 1 na 12. Oddzielnie raportować ukończone bramki implementacji i walidacji; nie liczyć samego planu ani testów innego repo do ANDROMEDY. Na podstawie tego audytu brak potwierdzonych bramek ANDROMEDY, a nie twierdzenie o nieistnieniu lokalnego kodu.

| Etap | Deliverable i bramka |
|---|---|
| A00 | Repo oparte na boilerplate, rejestry, pinning, licencje, CI i reprodukowalny manifest |
| A01 | Operator Dopplera i kalibracja jednostek; testy z analitycznym oracle i zdegenerowaną głębokością |
| A02 | Mała syntetyczna kostka PPV, forward model i znany truth, nieidentyczny generator testowy |
| A03 | M1/M2 i niezależny baseline tilted-ring; pomiar błędów i kalibracji |
| A04 | Wielopasmowe dane i ablacja M3/M4, maski braków |
| A05 | SOL-R z rzeczywistych danych MW, synthetic observer i holdout |
| A06 | M5: posterior, kalibracja, propagacja niepewności, kontrole negatywne |
| A07 | M6: stożek świetlny i wspólna epoka; test kiedy korekta nie pomaga |
| A08 | M7: adapter ewolucji BABE/standard physics; zachowanie masy i energii w zadeklarowanym modelu |
| A09 | MCI/SSI/ESI i multi-scale; stabilność rankingu, niezależna walidacja |
| A10 | Pilot realnej M31: footprint, atlas kandydatów, jawna nieidentyfikowalność |
| A11 | Benchmark M8/NOVA-X, reprodukcja end-to-end, raport i publiczny atlas z błędami |

Pierwszy eksperyment: przygotować dwie różne sceny 3D o identycznym widmie/PPV, trzecią o niezależnie mierzalnej ekstynkcji. Zmierzyć co M0–M3 faktycznie rozróżniają. Negatywna kontrola: zamiana warstw niewidoczna dla operatora; model nie może zgłosić pewności głębokości. Nie zaczynać od całego katalogu M31 ani symulacji atomowej galaktyki. Najpierw wykazać odzyskiwalność informacji.

## 13. Zasady dla kolejnego agenta

Przeczytaj AGENTS.md każdego repo przed zmianami, sprawdź stan gałęzi i aktualny brief, nie nadpisuj generowanego README. Zapisuj pytanie, przewidywanie, źródła, wynik i decyzję. Odróżniaj źródło przeczytane w całości od abstraktu. Nie usuwaj obalonych claims. Sprawdzaj licencje i kompatybilność wersji. Rozwijaj moduły upstream z własnymi testami, bez wymogu aby wszystkie eksperymentalne gałęzie działały w MVP. Każdy raport zawiera: co działa, co nie działa, co pozostaje nieznane, rzeczywiste metryki, implementację vs walidację, przypięte SHA, polecenia reprodukcji oraz najbliższy krok. Nie twórz niepotwierdzonych repozytoriów ani adresów. Nie interpretuj modelu chemii jako dowodu biosfery. Nigdy nie zastępuj nieznanych danych syntetycznym wynikiem bez jawnego oznaczenia.

## 14. Decyzje otwarte

Potwierdzić docelowy adres głównego repo ANDROMEDA (GERG pozostaje nieprzypisany); wyjaśnić relację GENESIS i BABE; wybrać pierwszy baseline i źródła danych; ustalić pierwsze falsyfikowalne progi; skontrolować licencje i konkretne SHA submodułów. Podział na profile i roadmapa są propozycją architektoniczną, nie wykonanym wdrożeniem. Nadrzędna decyzja: wszystkie rzeczywiście potrzebne własne projekty będą rozwijane niezależnie jako przypięte submoduły, z dwukierunkowym przepływem wyników i testów.
