# Historia zmian KitkuApp

## 1.12.1 — 02.01.2027
- Współpraca: po wyłączeniu i ponownym włączeniu trybu usunięte czynności, leki i wpisy nie wracają z pliku drugiego opiekuna, a jego starsze wersje nie nadpisują nowszych danych.
- Zmiany zrobione przy wyłączonej współpracy, np. przywrócona kopia zapasowa, po ponownym włączeniu trafiają do pozostałych opiekunów.

## 1.12.0 — 02.01.2027
- Nowy ekran „Badania kału” w Wynikach (piąty przycisk): Giardia, flotacja, biolugol i krew utajona jako „–” (ujemny) albo czerwony „+” (dodatni), do tego konsystencja i barwa.
- Import rozpoznaje badania kału z tabel wyników, z wiersza „Test na krew utajoną w kale” i ze zdań w opisie badania („Badanie kału: GIARDIA – Negatywny”).
- Próbka zbiorcza: gdy wydruk mówi o próbce „wszystkich kotów”, przy imporcie zaznaczasz zwierzęta, a każde dostaje kopię wyniku kału. To samo pole „Badanie kału dotyczy też” jest we wpisie.
- Szachownica moczu: erytrocyty i inne elementy osadu opisane jako „luźno / gęsto pokrywają pole widzenia” trafiają na skalę (liczne), a nie do „zapisu spoza słownika”.
- Ponowny import kartoteki rozpoznaje wizyty już zapisane, także gdy zmieniono w nich tytuł, opis albo badania – po usunięciu jednego błędnego wpisu wraca tylko on.

## 1.11.1 — 02.01.2027
- Szachownica moczu: badania z dni oddalonych najwyżej o 3 dni (np. badanie ogólne i UPC dzień później) w jednej kolumnie, z dopiskiem „+1 d” pod datą.
- Posiew opisany zdaniami („nie stwierdzono wzrostu drobnoustrojów”) i zapisany jako wiersz badania moczu trafia do wiersza „Posiew”.
- Barwa moczu: więcej opisów na skali, np. złoty, cytrynowy, miodowy (w normie), herbaciany, mleczny (poza normą).
- „Stosunek Na/K” nie trafia już do wiersza UPC i nie dostaje dopisku „białkomocz”.
- Nowe normy osadu: pasma śluzu, zlepy nabłonków, krople lipidowe i wałeczki lipidowe (u kota nieliczne w normie).
- Własna norma dla wyniku opisowego w oknie „Popraw wynik”, z zaznaczeniem „Wynik poza normą”.
- Import: poprawiony odczyt wyników moczu przechodzących na kolejną stronę, plusów zapisanych bez spacji („1.0 (++)g/l”) i wydruków Vetlab z interpretacją T4 przed badaniem moczu.

## 1.11.0 — 02.01.2027
- Aplikacja po angielsku (wersja testowa). Włączysz ją w Ustawieniach, w karcie Aplikacja: „Język / Language”. Bez tego nic się nie zmienia – aplikacja zostaje po polsku.
- Zapisane dane, kopie i współpraca działają tak samo w obu językach, więc każdy opiekun może wybrać swój.
- Przy pierwszej instalacji na telefonie w innym języku niż polski powitanie zaczyna się od wyboru języka.
- Import: odczyt angielskich wyników badania moczu i histopatologii z IDEXX oraz pełnych angielskich nazw biochemii (wersja testowa – sprawdź wartości przed zapisaniem).

## 1.10.5 — 01.01.2027
- Szachownica moczu: nowy wiersz „Posiew” – czerwone pole, gdy wyhodowano jakikolwiek drobnoustrój, zielone, gdy wszystkie posiewy są ujemne. Dotknięcie pokazuje listę posiewów.
- Stosunek białko/kreatynina (UPC) w osobnym wierszu z wartością w polu i oceną wg IRIS. Dotknięcie pokazuje białko, kreatyninę i stosunek.
- Wiersz „Białko (pasek)” pokazuje tylko wynik z paska – już nie liczbę z badania UPC.
- Wyniki paska, które w PDF trafiły pod „Opis wizyty”, są rozpoznawane jako badanie moczu. Zapisy „neg.”, „norm” i „poz.” mają teraz ocenę.
- Norma dla azotynów.

## 1.10.4 — 01.01.2027
- Badanie moczu: wbudowane normy dla kota i psa, gdy lecznica ich nie podaje – także dla nazw z kart wizyt („Gęstość względna”, „Odczyn (pH)”, „Krew w moczu”, „Osad: …”, skróty GLU, KET, BIL, BLD, PRO, UBG).
- Nowe normy opisowe: barwa (żółta – od słomkowej do bursztynowej) i przejrzystość (przejrzysty).
- Szachownica moczu: odczyn (pH) pod ciężarem właściwym oraz białko z paska.
- Poprawianie wyniku opisowego (np. barwy) nie wymaga już liczbowej normy.

## 1.10.3 — 01.01.2027
- Wyniki: skróty (Wszystkie, Szachownica moczu, Obrazowe i HP, ostatni parametr) w równych kafelkach po dwa w rzędzie.
- Profil: kafelki Wiek, Urodzony/Urodzona i Waga tej samej wysokości.
- Szachownica moczu: najnowsze badania z lewej, a na górze ciężar właściwy z wartością – niebieskie poniżej normy, zielone w normie, czerwone powyżej.

## 1.10.2 — 01.01.2027
- „Najbliższe do podania”: gdy odhaczysz całą porę przed czasem (np. leki podane wcześniej przed wyjazdem), karta od razu przechodzi do następnej pory.
- Bez powiadomienia o porze, której wszystkie pozycje są już odhaczone.

## 1.10.1 — 01.01.2027
- „Najbliższe do podania”: przycisk „Wszystko zrobione” zaznacza naraz wszystkie pozycje z danej pory.

## 1.10.0 — 01.01.2027
- Lekarz prowadzący w danych zwierzaka: imię i nazwisko lub lecznica oraz telefon. W profilu pojawia się przycisk z nazwą lekarza – dotknięcie otwiera wybieranie numeru.
- „Wymaga uwagi”: przy zaległym badaniu i innych przypomnieniach przycisk „Zadzwoń” do lekarza prowadzącego.
- Kartoteka PDF: lekarz prowadzący i telefon w danych zwierzaka.
- Współpraca: drobne zmiany w opisie karty.

## 1.9.2 — 31.12.2026 (poprawka po opinii od użytkownika)
- Okna formularzy zajmują najwyżej 80% wysokości ekranu, więc przyciski „Anuluj” i „Zapisz” nie chowają się pod przyciskami systemu (Pixel z Androidem 17).
- Krótszy formularz kału: opis typu w skali Purina widać tylko przy wybranym typie.
- Krótszy formularz objawu gastrycznego: leki pod przyciskiem „+ Zastosowano lek”, dodatkowe informacje zwinięte.

## 1.9.1 — 31.12.2026 (poprawka po opinii od użytkownika)
- Okna formularzy na Pixelach z Androidem 16 i 17: przyciski „Anuluj” i „Zapisz” nad przyciskami systemu, nie pod nimi.

## 1.9.0 — 31.12.2026 (na prośbę użytkownika)
- Leki, dobrostan i czynności w domu: jeden schemat „co N dni / tygodni / miesięcy”, np. lek co 8 tygodni bez przeliczania na dni. Miesiące liczone tego samego dnia miesiąca.
- Okna formularzy nie chowają się już pod przyciskami Androida (m.in. Pixel z Androidem 16 i 17).

## 1.8.2 — 31.12.2026
- Podsumowanie roku: obrazki w formacie relacji (1080×1920) z wolnym miejscem u góry i na dole – Instagram i Facebook nie zasłaniają już treści.

## 1.8.1 — 31.12.2026
- Objawy behawioralne: ocena świądu jako kafelek obok pozostałych objawów, z ostatnim wynikiem.
- Po miesiącu używania aplikacja jednorazowo poprosi o ocenę w Google Play.
- Linki do strony, podręcznika i polityki prywatności prowadzą pod nowy adres kitku.app.

## 1.8.0 — 30.12.2026 (na prośbę użytkownika)
- Treningi psa w sekcji Dobrostan: agility, nosework, mantrailing, obedience, canicross i inne dyscypliny albo własna nazwa.
- Trening ma dni tygodnia, godzinę, czas trwania i miejsce. Przypomnienie przychodzi z wyprzedzeniem: o czasie, 30 min, 1 h, 2 h przed albo dzień wcześniej.
- „Jak poszło?”: ocena i notatka po treningu trafiają do historii psa.
- Zawody, egzaminy i seminaria jako terminy jednorazowe (widoczne też w Terminach).
- „Do kalendarza”: trening albo zawody jednym dotknięciem w kalendarzu telefonu, np. Google – bez dostępu aplikacji do kalendarza.

## 1.7.3 — 30.12.2026
- Zgłoszenie z polisy: nagłówek „Załącznik nr…” na każdej stronie załącznika, z numerem strony („strona 1 z 4”).
- Nad nagłówkiem jest margines, żeby plik dało się wydrukować.
- Po utworzeniu pliku pojawia się przycisk „Zakończ i wróć do profilu”.

## 1.7.2 — 29.12.2026
- „Zgłoś szkodę” nazywa się teraz „Zgłoszenie z polisy”.
- Ponumerowane załączniki: numery w spisie na stronie tytułowej i nagłówek „Załącznik nr…, data, nazwa” na górze pierwszej strony każdego załącznika.

## 1.7.1 — 29.12.2026
- Histopatologia i cytologia: ocena „Wynik prawidłowy? Tak / Nie” z notatkami, jak przy badaniach obrazowych. Stan zdrowia bierze pod uwagę tylko tę ocenę.
- Badanie kilku okolic (np. „USG jamy brzusznej, USG tarczycy”): osobna ocena i notatki dla każdej okolicy – w szczegółach, na liście badań obrazowych i w Stanie zdrowia.

## 1.7.0 — 29.12.2026 (na prośbę użytkownika)
- Ubezpieczenie zwierzęcia: ubezpieczyciel, numer i ważność polisy w edycji zwierzaka. Przypomnienie 30 dni przed końcem polisy.
- Profil → Terminy i historia: karta polisy z przyciskiem „Zgłoś szkodę” (widoczna przy wpisanej polisie).
- Zgłoś szkodę: jeden plik PDF ze strony tytułowej (zwierzę, polisa, zdarzenie, spis dokumentów, suma rachunków), dokumentów z wybranych wizyt, zdjęć lub plików rachunków i innych dokumentów, z opcjonalnym podsumowaniem profilu. Do udostępnienia albo zapisania.
- Historia zgłoszeń przy polisie ze statusem: nowe, przyjęte, wypłacone.

## 1.6.1 — 29.12.2026
- Wyniki: krótkie wykresy przy parametrach zmieniają kolor linii – turkus w normie, czerwony powyżej, niebieski poniżej.

## 1.6.0 — 28.12.2026
- Historia: wizyty, badania i rozmowy telefoniczne z jednego dnia w jednej karcie (np. wyniki krwi, karta wizyty i opis USG z osobnych plików). „Pokaż wpisy” rozwija listę wpisów dnia.

## 1.5.6 — 28.12.2026 (poprawka po opinii od użytkownika)
- Wyniki: histopatologia i cytologia na liście badań obrazowych (teraz „Badania obrazowe i histopatologia”), z rodzajem badania z tytułu.

## 1.5.5 — 28.12.2026
- Podsumowanie roku: poprawka liczenia dni.

## 1.5.4 — 28.12.2026
- Podsumowanie roku: poprawki w liczbach.

## 1.5.3 — 28.12.2026 (poprawka po opinii od użytkownika)
- Import historii wizyt z kilkoma wpisami jednego dnia (np. USG i wyniki z laboratorium albo wynik i rozmowa telefoniczna): kolejne wpisy z tego dnia nie są już pomijane jako duplikaty.
- Import historii wizyt: wyniki histopatologii i cytologii zapisywane jako opis badania (przedmiot badania, rozpoznanie, komentarz) w kategorii „Histopatologia”.

## 1.5.2 — 28.12.2026 (poprawka po opinii od użytkownika)
- Nowa wizyta z USG: można wybrać kilka okolic naraz (np. jamę brzuszną i tarczycę).

## 1.5.1 — 28.12.2026 (poprawka po opinii od użytkownika)
- Edycja wpisu: kartę wizyty z badaniem bez wyników (np. biochemia w osobnym PDF z laboratorium) można zapisać bez dopisywania wyników.
- Edycja wpisu: pola „Placówka” i „Lekarz” są zawsze dostępne.
- Badania opisowe (USG, RTG, echo serca): pole „Notatki” jest zawsze dostępne, niezależnie od oceny „Wynik prawidłowy?”.
- Nowa wizyta z USG: wybór okolicy (jamy brzusznej, tarczycy, pęcherza moczowego, inne). Termin „USG jamy brzusznej” zalicza tylko USG jamy brzusznej albo bez podanej okolicy.
- Badania obrazowe: na liście rodzaj badania z tytułu (np. „USG tarczycy”), a w szczegółach przesunięcie w bok otwiera poprzednie albo następne badanie.

## 1.5.0 — 28.12.2026 (na prośbę użytkownika)
- Najbliższe do podania: przycisk „Przesuń pominięte na później” przy minionej porze z czymś niezrobionym. Reszta trafia do „Pominięte do weryfikacji”, a karta od razu pokazuje kolejną porę.
- Wyniki z zagranicy: rozpoznawanie angielskich nazw badanych parametrów.
- Import PDF: wstępne odczytywanie angielskich raportów laboratorium IDEXX (wersja testowa – sprawdź wartości przed zapisaniem).

## 1.4.4 — 28.12.2026 (poprawka po opinii od użytkownika)
- Tryb współpracy: już scalone zmiany opiekuna nie wracają jako „Nowe zmiany” przy każdym sprawdzeniu.
- Gdy u opiekunów nic się nie zmieniło, na chwilę pojawia się „Brak nowych zmian od opiekunów” z czasem ostatniej zmiany w ich plikach.

## 1.4.3 — 28.12.2026 (poprawka po opinii od użytkownika)
- Szczegóły wpisu: błędnie odczytaną grupę wyników można usunąć w całości – dotknij nazwy grupy, potem „Usuń całą grupę”.

## 1.4.2 — 28.12.2026 (na prośbę użytkownika)
- Poprawione objaśnienia w aplikacji: nieaktualne opisy po ostatnich zmianach (zdjęcie zwierzaka, Wyniki, przycisk „Podane, zamknij”, współpraca, przypomnienia jednorazowe).
- Statystyki kuwety: poprawiona norma w skali Purina (2–3) i opis biegunki (typ 6–7).
- Drobne poprawki stylu i spójności tekstów.

## 1.4.1 — 28.12.2026 (na prośbę użytkownika)
- Powitanie: poprawione teksty, m.in. o kółkach opieki i wyłączaniu trybu grywalizacji.

## 1.4.0 — 27.12.2026 (na prośbę użytkownika)
- Badania opisowe (USG, RTG, tomografia, echo serca): zamiast pola „Wynik OK” wybór „Wynik prawidłowy? Tak / Nie”.
- Po wybraniu „Nie” można wpisać nieprawidłowości – pokażą się w Stanie zdrowia, w szczegółach wpisu i na liście badań obrazowych.
- Lista badań obrazowych pokazuje „✓ Wynik prawidłowy” albo wpisane nieprawidłowości.
- Wyniki: „Ostatnie badanie” pokazuje tylko wyniki laboratoryjne – bez pomiarów domowych i objawów.
- Zwierzaki: zdjęcie zmienisz w profilu zwierzaka – na liście dotknięcie zdjęcia otwiera profil.

## 1.3.2 — 27.12.2026 (na prośbę użytkownika)
- Pomiary domowe: „Zdjęcia zmian” to teraz przycisk w siatce pomiarów, a wyjaśnienie jest w oknie galerii.

## 1.3.1 — 27.12.2026 (poprawka po opinii od użytkownika)
- Tryb współpracy: odhaczenie przyciskiem w powiadomieniu od razu trafia do Twojego pliku (wcześniej czekało do otwarcia aplikacji).
- Pliki opiekunów są czytane przy każdym sprawdzeniu, a pół minuty po otwarciu aplikacji jeszcze raz – Dysk Google bywa, że najpierw podaje starszą kopię.
- Wyniki: odstęp między wyborem zwierzaka a wyszukiwarką.

## 1.3.0 — 27.12.2026 (na prośbę użytkownika)
- Wyniki: wyszukiwarka parametrów od razu na górze, a pod nią skróty – wszystkie parametry, szachownica moczu, badania obrazowe, rozmazy krwi i ostatnio oglądany parametr.
- Nowa karta „Ostatnie badanie”: data, liczba parametrów i ile jest poza normą – dotknięcie otwiera wpis z wynikami.
- Parametry poza normą i przypięte pokazują ostatnią wartość, datę i krótki wykres.
- Nad wykresem pasek do przełączania parametrów poza normą i przypiętych bez wracania do listy.
- Zakres wykresu: 6 miesięcy, rok albo wszystko. Domyślnie ostatni rok.
- Dotknięcie punktu na wykresie pokazuje dymek z wynikiem, datą i normą oraz „Przejdź do badania”.
- Pod wykresem 5 ostatnich wyników, „Pokaż wszystkie” rozwija listę.
- Po powrocie z wpisu Wyniki wracają w to samo miejsce.

## 1.2.3 — 27.12.2026 (na prośbę użytkownika)
- Wyniki: gdy norma parametru zmieniała się w czasie, przy każdym wyniku pod wykresem widać normę z danego badania.
- Badania obrazowe (USG, RTG, tomografia, echo serca): cały opis badania razem z wnioskami w jednym polu „Opis”, także przy edycji wpisu.
- Lista badań obrazowych jest krótsza – bez fragmentów opisu.

## 1.2.2 — 27.12.2026 (poprawka po opinii od użytkownika)
- Informacja o nowych zmianach od opiekunów zostaje na Pulpicie i w Lekach do przejścia na inną kartę albo zamknięcia (wcześniej znikała po kilku sekundach).
- Zmiany z kilku synchronizacji w tle są zebrane w jednej informacji.

## 1.2.1 — 26.12.2026 (poprawka po opinii od użytkownika)
- Pulpit: po zniknięciu paska synchronizacji nie zostaje pusta przestrzeń.

## 1.2.0 — 26.12.2026 (poprawka po opinii od użytkownika)
- Tryb współpracy: podczas sprawdzania plików opiekunów na Pulpicie i w Lekach widać pasek „Sprawdzam zmiany od opiekunów…”, a lista „Najbliższe do podania” jest lekko wyszarzona.
- Po scaleniu pasek pokazuje, kto i co zmienił. Gdy pliku nie udało się odczytać, jest przycisk „Ponów”.
- Szybsza synchronizacja: pliki opiekunów bez zmian nie są pobierane ponownie.
- Zmiany od opiekunów sprawdzane są też w tle, mniej więcej co godzinę.
- Twój plik zapisuje się od razu po wyjściu z aplikacji.
- W ustawieniach współpracy widać, ile trwało pobieranie i scalanie.

## 1.1.0 — 26.12.2026
- Dobrostan: czynności domowe wspólne dla całego domu – wymiana wody, mycie misek, czyszczenie kuwet, wymiana żwirku, pranie legowisk, filtr fontanny albo własne. Dodasz je przyciskiem „+ Dom”, mają pory i przypomnienia jak inne czynności, a w „Najbliższe do podania” pokazują się w wierszu „Dom”.
- Czynności domowe nie wpływają na kółka opieki zwierzaków, ale dają punkty opiekuna.
- Nowa odznaka.

## 1.0.4 — 26.12.2026
- Podsumowanie roku: karta z liczbami roku mieści się na ekranie także po dojściu dni z pełnymi kółkami.

## 1.0.3 — 25.12.2026
- Podsumowanie roku: nowe statystyki.

## 1.0.2 — 25.12.2026
- Podsumowanie roku: na ostatniej karcie zostaje jeden przycisk „Zapisz wszystkie karty”, umieszczony wyżej. Pojedynczą kartę nadal udostępnisz ikoną u góry.
- Zapisane karty mają numery w nazwie (01, 02…) i układają się w galerii po kolei. Ostatnia karta, z samym przyciskiem, nie jest zapisywana.

## 1.0.1 — 25.12.2026
- Podsumowanie roku: karty współpracy nazywają się teraz „Wspólna opieka” i „Więcej statystyk”. Seria wspólnych dni i najlepszy dzień przeszły na kartę „Wspólna opieka”, więc druga karta mieści się w całości na ekranie.

## 1.0.0 — 25.12.2026 (poprawka po opinii od użytkownika)
- Pierwsza publiczna wersja – KitkuApp jest już w Google Play.
- Leki: jeśli dziś minęła wcześniejsza pora z czymś nieodhaczonym, nad „Najbliższe do podania” pojawia się pasek „Pominięte do weryfikacji”. Po rozwinięciu pokazuje listę od początku dnia – możesz odhaczyć pozycje po kolei albo wszystkie naraz, a jeśli coś faktycznie nie zostało podane, ukryć pasek do końca dnia.

## 0.84.4 — 25.12.2026
- Porządki techniczne zgodne z zaleceniami Google Play: nowsza wersja biblioteki odpowiedzialnej za wyświetlanie bez ramki i bez przestarzałych ustawień kolorów pasków systemowych.

## 0.84.3 — 25.12.2026
- Podsumowanie roku: poprawiona karta wspólnej opieki – procenty sumują się do 100, a podział ról pokazuje osobno leki i dobrostan.
- Podsumowanie roku: nowa karta o rytmie opieki – dni tygodnia, pory odhaczania i zwierzak, przy którym każdy opiekun odhaczał najczęściej.

## 0.84.2 — 25.12.2026
- Podsumowanie roku: sekcja o nowych zwierzakach pojawia się od drugiego roku korzystania z aplikacji i mieści się na ekranie także przy większej liczbie zwierząt.

## 0.84.1 — 24.12.2026
- Podsumowanie roku: widać 4 ostatnio zdobyte odznaki, a ich podpisy nie są już ucinane.
- Liczby równe zero nie pojawiają się w podsumowaniu.

## 0.84.0 — 24.12.2026
- Nowa odznaka.
- Zdobyte odznaki za eksport kartoteki, udostępnienie zwierzaka i inne zdarzenia zapisują się w kopii zapasowej.

## 0.83.0 — 24.12.2026
- Nowa odznaka.

## 0.82.7 — 24.12.2026
- Liczby z wieloma miejscami po przecinku (np. waga w profilu, wartość z dokumentu pod wynikiem) są zaokrąglane.
- Kafelki zwierzaków na Pulpicie pokazują pełny wiek, a jednostka w podsumowaniu wykresu nie łamie się na dwie linie – tekst zmniejsza się, gdy brakuje miejsca.

## 0.82.6 — 23.12.2026 (poprawka po opinii od użytkownika)
- Dobrostan: przyciski czynności mają ikonę nad nazwą w dwóch liniach, a długie słowa (np. „Wyczesywanie”) mieszczą się w całości. Krótszy tytuł okna.

## 0.82.5 — 23.12.2026 (poprawka po opinii od użytkownika)
- Zdjęcia zmian: przycisk zdjęcia w aparacie ma większy zapas od dolnej krawędzi ekranu (także na telefonach z nawigacją gestami, np. Pixel).
- Dobrostan i pomiary domowe w profilu: przyciski tworzą równą siatkę w trzech kolumnach, z nazwami w dwóch liniach – zamiast rozsypanych przycisków różnej szerokości.

## 0.82.4 — 23.12.2026 (poprawka po opinii od użytkownika)
- Zdjęcia zmian: przycisk zdjęcia w aparacie i pozostałe przyciski na dole galerii, podglądu i porównania nie chowają się już pod paskiem nawigacji Androida.
- W podglądzie zdjęcia pole „Miejsce” jest nad zdjęciem, więc nie zasłania go klawiatura.
- Dobrostan: czynność znów wybierasz przyciskami (mniejszymi niż wcześniej) zamiast listy rozwijanej.
- Poprawki trybu grywalizacji.

## 0.82.3 — 23.12.2026 (poprawka po opinii od użytkownika)
- Formularz dobrostanu: czynność wybierasz z listy rozwijanej albo wpisujesz własną – okno jest dużo krótsze.
- Okna formularzy zostawiają miejsce na pasek nawigacji także na telefonach, które go nie zgłaszają (np. Samsung z przyciskami).

## 0.82.2 — 23.12.2026
- Podsumowanie roku: przyciski i stopka nie chowają się pod paskiem nawigacji.

## 0.82.1 — 23.12.2026 (poprawka po opinii od użytkownika)
- Okna formularzy nie chowają już przycisków „Anuluj” i „Zapisz” pod paskiem nawigacji Androida.
- Formularz dobrostanu jest krótszy: mniejsze podpowiedzi czynności (po kilka w wierszu), bez opcji „co tydzień” – dowolny odstęp wpiszesz w polu „albo co … dni”.

## 0.82.0 — 23.12.2026
- Dwie nowe odznaki.
- Odznaki w karcie Opiekun są ułożone od ostatnio zdobytych.

## 0.81.1 — 23.12.2026
- Podsumowanie roku: liczby na kartach nie łamią się na dwie linie.
- Podsumowanie roku tworzy się raz i przy kolejnych otwarciach wygląda tak samo.

## 0.81.0 — 23.12.2026 (na prośbę użytkownika)
- Tryb grywalizacji jest teraz domyślnie włączony: kółka opieki na Pulpicie, odhaczanie leków i czynności oraz karta Opiekun z poziomami i odznakami. Wyłączysz go w Ustawieniach, w karcie Aplikacja.
- Nowa odznaka.
- Powitanie w aplikacji opowiada też o grywalizacji, a jego ikony mają kolory aplikacji.
- Przy numerze chipa podpowiedź, skąd go wziąć, jeśli nie ma go w książeczce.

## 0.80.2 — 23.12.2026 (na prośbę użytkownika)
- W przełącznikach zwierzaków (Leki, Wyniki, formularze, kalendarz) zdjęcia niewybranych zwierzaków są wyszarzone – od razu widać, który jest aktywny.

## 0.80.1 — 23.12.2026
- Podsumowanie roku: nowy układ liczb na kartach zwierzaków i więcej miejsca nad paskiem nawigacji.

## 0.80.0 — 23.12.2026 (poprawka po opinii od użytkownika)
- Okna z formularzami (np. lek, dobrostan, lek podany jednorazowo) dopasowują się do klawiatury: przyciski „Anuluj” i „Zapisz” są zawsze widoczne, a treść da się przewinąć.
- Jednorazowe przypomnienie: zamiast pola „Co” wybierasz badania z listy (można kilka naraz, np. USG, morfologia, mocz). „Inne…” pozwala wpisać coś spoza listy. Ten sam formularz otwiera „+ Zadanie” w profilu.
- Przypomnienia dodane ręcznie zamykasz tylko sam – usunęliśmy niejasne „zamknij automatycznie po wpisie z badaniem”.
- Nowa wizyta: gdy czegoś brakuje do zapisu, formularz przewija się do tego miejsca i podświetla je na czerwono z opisem. Przy brakującym wyniku podpowiada, że wyniki można wczytać z pliku PDF z lecznicy.
- Profil zwierzaka: wyraźny przycisk „Kolejność i widoczność sekcji” na dole zakładki „Stan zdrowia”.

## 0.79.0 — 23.12.2026
- Profil zwierzaka ma dwie zakładki: „Stan zdrowia” oraz „Terminy i historia” (do zrobienia, terminy badań i historia). Mniej przewijania, a po przewinięciu zakładki są przypięte pod imieniem.
- Wybrana zakładka zostaje przy przesunięciu do innego zwierzaka.
- Tryb grywalizacji: nowy poziom opiekuna też pojawia się jednorazowo na Pulpicie. Kilka nowości naraz (poziom i odznaki) trafia do jednej wspólnej karty.

## 0.78.1 — 23.12.2026 (poprawka po opinii od użytkownika)
- Zdjęcia zmian są teraz w sekcji Pomiary domowe, pod objaśnieniem kropek na wykresach – nie dotyczą tylko świądu.

## 0.78.0 — 23.12.2026
- Tryb grywalizacji: po zdobyciu nowej odznaki albo jej wyższego poziomu na Pulpicie pojawia się jednorazowo karta z odznaką. Przycisk „Zobacz w Opiekunie” przenosi do wszystkich odznak.

## 0.77.1 — 23.12.2026 (poprawka po opinii od użytkownika)
- Zdjęcia zmian: opis na dole galerii nie chowa się już za przyciskami systemowymi telefonu.

## 0.77.0 — 23.12.2026 (na prośbę użytkownika)
- Nowość: zdjęcia zmian. W profilu, pod oceną świądu, przycisk „Galeria” pokazuje zdjęcia skóry, rany lub innej zmiany na osi czasu, przy każdym dniu z wynikiem oceny świądu.
- Zdjęcia dodasz z galerii telefonu (data zdjęcia przypisze je do dnia) albo aparatem w aplikacji.
- Aparat nakłada półprzezroczysty cień poprzedniego zdjęcia, więc łatwo zrobić takie samo ujęcie. O dostęp do aparatu aplikacja pyta dopiero przy pierwszym zdjęciu.
- Zdjęcia z aparatu zapisują się też w galerii telefonu, w albumie „KitkuApp – zdjęcia zmian”.
- Zdjęcia możesz przypisać do miejsca (np. łapa przednia) i porównać dwa dni obok siebie albo suwakiem.
- Zdjęcia zmian zostają w telefonie: nie trafiają do kopii zapasowej ani do współpracy.

## 0.76.2 — 23.12.2026
- Podsumowanie roku liczy się w tle, bez zawieszania aplikacji, i ma nowe karty zwierzaków.
- Zapis wszystkich kart do galerii pokazuje postęp.

## 0.76.1 — 23.12.2026 (poprawka po opinii od użytkownika)
- Kafelki zwierzaków na Pulpicie znów wyglądają jak wcześniej.
- Tryb grywalizacji: w „Opieka dziś” mieści się do 6 zwierzaków w rzędzie, 7–12 w dwóch wyśrodkowanych rzędach, a dopiero przy większej liczbie kółka przewijają się w bok.

## 0.76.0 — 23.12.2026
- Nowe podsumowanie roku z liczbami opieki i kartami zwierzaków – pojawi się 31 grudnia.
- Poprawka: zapisanie zmian w danych zwierzaka (np. wagi albo zdjęcia) nie kasuje już ustawionej dla niego częstotliwości badań.

## 0.75.1 — 22.12.2026
- Przed usunięciem zwierzaka aplikacja proponuje zapisać jego pełną kartotekę do osobnego pliku. Zachowasz w ten sposób informacje albo przekażesz je nowej rodzinie, np. z domu tymczasowego. Plik wczytasz przyciskiem „Importuj zwierzęta”.

## 0.75.0 — 22.12.2026 (na prośbę użytkownika)
- Pulpit: do 6 zwierzaków mieści się w jednym wierszu (mniejsze kafelki z plakietką na zdjęciu), 7–12 w dwóch wyśrodkowanych wierszach, a dopiero przy większej liczbie kafelki przewijają się w bok.
- Dobrostan: nowa czynność „Fizjoterapia w domu”.
- Tryb grywalizacji we współpracy: w karcie Opiekun nowa sekcja Współpraca – kto ile odhaczył dziś i w ostatnich 7 dniach. W „Najbliższe do podania” przy odhaczonej pozycji widać inicjał osoby.
- Nowa odznaka dla współopiekunów.

## 0.74.2 — 22.12.2026
- Porządki w kodzie: usunięty eksperymentalny asystent AI, testowany w osobnej wersji aplikacji.

## 0.74.1 — 22.12.2026
- Karta Ustawień „Wygląd” nazywa się teraz „Aplikacja”.

## 0.74.0 — 22.12.2026 (na prośbę użytkownika)
- Nowy, eksperymentalny tryb grywalizacji. Włączysz go w Ustawieniach, w karcie Wygląd; domyślnie jest wyłączony.
- Na Pulpicie każdy zwierzak ma trzy kółka opieki: leki, dobrostan i obserwację. Najpierw widać zwierzaki, którym czegoś brakuje.
- W karcie Leki, w „Najbliższe do podania”, odhaczasz kółkiem podany lek albo wykonaną czynność. Przycisk w powiadomieniu odhacza całą porę.
- Nowa karta Opiekun pokazuje poziom, punkty i odznaki z pięcioma poziomami: od brązu do diamentu.
- Odhaczenia trafiają też do współopiekunów. Wyłączenie trybu niczego nie usuwa.

## 0.73.1 — 22.12.2026
- Wersja testowa grywalizacji: piąty poziom odznak i nowa odznaka.

## 0.73.0 — 22.12.2026
- Wersja testowa grywalizacji: nowe odznaki.

## 0.72.3 — 22.12.2026
- Wersja testowa grywalizacji: nowy wygląd odznak.

## 0.72.2 — 22.12.2026
- Wersja testowa grywalizacji: legenda kółek opieki, najpierw zwierzaki, którym czegoś brakuje.

## 0.72.1 — 22.12.2026
- Wersja testowa grywalizacji: płynniejsze działanie i wyraźniejszy znak pełnego dnia.

## 0.72.0 — 22.12.2026
- Wersja testowa grywalizacji: kółka opieki na Pulpicie i karta Opiekun z poziomem i odznakami.

## 0.71.3 — 22.12.2026
- Płynniejsze przewijanie Pulpitu.
- Wersja testowa grywalizacji: licznik wykonanych pozycji.

## 0.71.2 — 22.12.2026
- Wersja testowa grywalizacji: odhaczanie w „Najbliższe do podania”.

## 0.71.1 — 22.12.2026
- Wersja testowa grywalizacji przeniesiona do osobnej aplikacji dla testerów.

## 0.71.0 — 22.12.2026
- Wersja testowa grywalizacji: zapisywanie podanych leków i wykonanych czynności.

## 0.70.3 — 22.12.2026 (na prośbę użytkownika)
- Wizytę bez wydruku dodasz teraz w karcie Dane przyciskiem „Uzupełnij wizytę ręcznie”, pod „Wybierz PDF lub zdjęcia”.
- Z Pulpitu zniknął przycisk „+”, a z Historii w profilu przycisk „+ Wizyta”. Wyszukiwarka Historii ma dzięki temu więcej miejsca.

## 0.70.2 — 22.12.2026 (poprawka po opinii od użytkownika)
- Ustawienia: bez nagłówków, które powtarzały nazwę karty (Co ile badać, Kopia zapasowa, Tryb współpracy, Wygląd), i bez pustego odstępu pod kartami.

## 0.70.1 — 22.12.2026 (poprawka po opinii od użytkownika)
- Ustawienia: wszystkie cztery karty widać naraz, z ikoną nad krótką nazwą (Powiadomienia, Kopia, Współpraca, Wygląd), bez przewijania w bok.

## 0.70.0 — 21.12.2026 (na prośbę użytkownika)
- Nowe Ustawienia otwierane kołem zębatym na Pulpicie (zamiast dzwonka). Mają karty u góry: Powiadomienia, Kopia zapasowa, Współpraca, Wygląd i informacje.
- Powiadomienia: co ile badać, kiedy przypominać, a także włączniki leków, dobrostanu i zapasów (te same co w karcie Leki).
- Częstotliwość badań ustawiana osobno „u kotów” i „u psów”. Wiersz psów pojawia się, gdy masz psa.
- Karta Dane służy teraz tylko do importu wyników: pliki PDF i zdjęcia oraz folder z wynikami.
- Usunięty import kuwety i wymiotów z arkusza. Wcześniej zaimportowane wpisy zostają.
- Ujednolicone nazwy: „+ Wizyta” zamiast „+ Wpis”, „Nowa wizyta”, legenda kalendarza „wizyta lub badanie / termin lub przypomnienie”.

## 0.69.0 — 21.12.2026 (na prośbę użytkownika)
- Kalendarz przeniesiony na Pulpit, pod „Wymaga uwagi”. Osobna karta Kalendarz zniknęła z dolnego paska.
- Kalendarz ma filtr rodzajów: wizyty i badania, terminy i przypomnienia, objawy gastryczne, objawy behawioralne. Filtr działa na kropki i listę pod kalendarzem.
- Przypomnienia jednorazowe są teraz na Pulpicie: po terminie i z najbliższych 30 dni, reszta pod „Pokaż wszystkie”. Z ustawień przypomnień zniknęły.
- „Wymaga uwagi” bez „+ Wpis” i dzwonka. „Przesuń” i „Nie przypominaj” stoją w jednym wierszu.
- Sekcje „Przypomnienia jednorazowe” i „Kalendarz” można zwijać.
- Z Pulpitu zniknęły sekcje „Zaplanowane” i „Ostatnie wpisy” – zaplanowane wizyty widać w kalendarzu.

## 0.68.2 — 21.12.2026 (poprawka po opinii od użytkownika)
- Historia objawów gastrycznych jest stale widoczna pod objawami, bez dotykania nagłówka. Rodzaje (wymioty, biegunka) nadal się rozwijają.

## 0.68.1 — 21.12.2026 (poprawka po opinii od użytkownika)
- Wyniki: kał, wymioty, biegunka i zmiana apetytu zniknęły z listy pomiarów domowych i z „Poza normą”. Kał jest w Statystykach kuwety, a objawy w profilu zwierzaka.
- Pełne nazwy dla kolejnych skrótów z analizatorów, np. GRA – granulocyty, RETIC-HGB – hemoglobina w retikulocytach, CREA, ALKP, MID.

## 0.68.0 — 21.12.2026 (na prośbę użytkownika)
- Historia objawów gastrycznych rozwija się od razu pod objawami, bez osobnego okna.
- Wyniki: pod skrótami parametrów pełne nazwy, np. WBC – leukocyty (krwinki białe). Widać je też nad wykresem, a wyszukiwarka je rozpoznaje.
- Poprawiony napis „też:” przy parametrach bez innych nazw.
- Pulpit: przycisk „Nie przypominaj” przy alertach. Termin badania można wyłączyć dla zwierzaka albo ukryć do następnego terminu, a przypomnienie jednorazowe usunąć.
- Pulpit: ikony przy alercie w jednym, równym rzędzie.
- Przycisk „Importuj zwierzęta” w dwóch wierszach, tak jak „Eksportuj zwierzęta”.

## 0.67.0 — 21.12.2026 (na prośbę użytkownika)
- Zapasy leków: nad listą przełącznik „Powiadom, kiedy zapas jest mniejszy niż X dni”. Powiadomienie przychodzi raz po spadku poniżej progu i drugi raz przy 2 dniach zapasu.
- Przypomnienia: nowa kontrola gruczołów okołoodbytniczych. Domyślnie co 12 miesięcy u kotów i co 6 u psów, z podpowiedzią o częstszych kontrolach przy nawracających problemach.
- Dobrostan: nowe czynności „Zakraplanie oczu” (z polem „Czym”) i „Smarowanie dziąseł”.
- Karty dobrostanu wyglądają tak samo jak karty leków.
- Ciemny ekran startowy w trybie ciemnym – także gdy ciemny motyw jest wybrany tylko w aplikacji (Android 12 i nowsze).
- „Przekaż zwierzę” nazywa się teraz „Udostępnij zwierzę”. Wyśrodkowany napis na przycisku eksportu.

## 0.66.0 — 21.12.2026 (na prośbę użytkownika)
- Nowe w karcie Dane: „Przekaż zwierzę”. Zaznaczasz zwierzaki i działy: wszystkie dane, leki i dobrostan, diety i fizjoterapia, wyniki i badania, pomiary i objawy albo notatki i zadania.
- Plik dla KitkuApp odbiorca wczyta przyciskiem „Importuj zwierzę”, np. dom tymczasowy przekazuje kartotekę nowemu domowi. Plik zawiera zdjęcie zwierzaka, bez oryginałów PDF.
- Dla kogoś bez aplikacji, np. petsittera, możesz zapisać PDF z wybranymi działami, także z listą dobrostanu.
- Import pokazuje zawartość pliku. Gdy zwierzak już jest w aplikacji, wybierasz, czy go uzupełnić, czy dodać jako nowego. Import niczego nie usuwa i można go cofnąć.
- Dobrostan: data startu w formularzu, od której liczy się np. „co tydzień”.
- Dobrostan ma własny przełącznik powiadomień, niezależny od leków.

## 0.65.3 — 21.12.2026
- Tylko testowa wersja z asystentem AI: pobieranie modelu jest śledzone po przejściu na inny ekran i po ponownym otwarciu aplikacji. Asystent włącza się sam, gdy model jest gotowy.
- Aplikacja pokazuje przyczynę błędu pobierania, a przy braku postępu wolne miejsce i przycisk „Spróbuj ponownie”.

## 0.65.2 — 21.12.2026
- Sekcja „Pielęgnacja” w karcie Leki nazywa się teraz „Dobrostan”, karta „Leki i dobrostan”. Kanał powiadomień w ustawieniach telefonu też nazywa się „Dobrostan”.

## 0.65.1 — 21.12.2026 (poprawka po opinii od użytkownika)
- Ocena świądu: na niektórych telefonach przesunięcie suwaka o jeden krok nadal pokazywało 0. Wynik jest teraz zaokrąglany do najbliższej wartości, więc pokazuje i zapisuje to, co zaznaczono na suwaku.

## 0.65.0 — 21.12.2026
- Przygotowanie eksperymentalnego asystenta AI (Gemini Nano, działa w całości w telefonie). Na razie tylko w osobnej wersji testowej, poza Google Play.

## 0.64.0 — 21.12.2026 (na prośbę użytkownika)
- Nowa sekcja „Pielęgnacja” w karcie Leki: mycie zębów, wyczesywanie, zabawa, pazury, uszy albo własna czynność.
- W oknie „+ Pielęgnacja” wybierasz czynność, preparat (np. pastę), zwierzaki, częstotliwość i pory.
- Pielęgnacja pojawia się w „Najbliższe do podania” i ma przypomnienia jak leki, ale w osobnym kanale powiadomień z przyciskiem „Zrobione, zamknij”.
- Pielęgnacja nie trafia do kartoteki dla lekarza ani do dodatkowych informacji w objawach.
- Leki mają ikonę kapsułki, a czynności pielęgnacyjne – własne ikony.

## 0.63.0 — 20.12.2026 (na prośbę użytkownika)
- Konsystencję kału oceniasz teraz w skali Purina (1–7), której używa wielu weterynarzy. Ideał to 2, norma 2–3, 4–5 to kał luźny, a 6–7 biegunka.
- Formularz kału opisuje każdy typ według karty Purina.
- Typ 6 i 7 dodaje biegunkę w objawach gastrycznych.
- Zapisane wpisy przeliczają się same: Bristol 1 i 2 → 1, 3 → 2, 4 → 3, 5 → 4, 6 → 6 (teraz biegunka), 7 → 7. Po aktualizacji aplikacja raz pokazuje tę tabelę.
- Kopie zapasowe, pliki współopiekuna ze starszej wersji i arkusze z kolumną „Skala bristolska” też są przeliczane przy wczytaniu.
- Wykresy, podsumowanie z 30 dni, kartoteka PDF i podpowiedzi w FIBDAI/CIBDAI liczą według nowej normy.

## 0.62.1 — 20.12.2026
- Objawy gastryczne: w trzech licznikach („od ostatniej biegunki”, „od ostatnich wymiotów”, „od ostatniej zmiany apetytu”) liczba dni i data są zawsze na tym samym poziomie, nawet gdy opis zajmuje więcej wierszy.

## 0.62.0 — 20.12.2026 (na prośbę użytkownika)
- Formularz kału: każdy typ w skali bristolskiej ma krótki opis, np. „zwarty, ale nie twardy; nie brudzi przy podnoszeniu”.
- Przy każdym typie widać odpowiednik w karcie Purina. Tam ideał to 2, a w skali bristolskiej typ 3.

## 0.61.1 — 19.12.2026
- Kartoteka PDF: przyjmowane leki w tabeli z kolumnami lek, dawka, ile razy (np. „2× dziennie” z porami podania) i od kiedy. Uwagi do leku są pod jego nazwą.

## 0.61.0 — 19.12.2026 (na prośbę użytkownika)
- Pomiary domowe: nowy pomiar „Temperatura ciała” (°C) z normą dla kota 38,0–39,2 °C, a dla psa 37,5–39,2 °C. Wynik trafia na wykres w Pomiarach domowych.
- Edycja wpisu: można poprawić wszystkie pola widoczne w szczegółach badania, także interpretację, leki, placówkę i lekarza z importu.

## 0.60.1 — 19.12.2026 (poprawka po opinii od użytkownika)
- Objawy gastryczne: w dodatkowych informacjach przy lekach jednorazowych widać godzinę podania (np. „19.12.2026, 08:54 jednorazowo …”). Leki z tego samego dnia są ułożone od najpóźniejszego podania.
- Zapisane wcześniej objawy uzupełniają się o godziny same po uruchomieniu aplikacji.

## 0.60.0 — 19.12.2026 (na prośbę użytkownika)
- Objaw gastryczny: przy jednym objawie można zapisać kilka leków („+ Kolejny lek”), np. dwa leki podane razem przy biegunce.
- Dla każdego leku można wybrać godzinę podania. Domyślnie przy objawie z dziś jest to bieżąca godzina.

## 0.59.4 — 18.12.2026
- Stan zdrowia: najpierw wyniki poza normą z podaną normą, potem badania opisowe (USG, stomatologia itp.), w obu grupach od najnowszych. Nagłówki „wynik” i „norma” stoją teraz nad tabelą wyników.

## 0.59.3 — 18.12.2026
- Szybsze przełączanie kart: terminy badań, alerty i kolejność zwierzaków są liczone od nowa tylko po zmianie danych.
- Zapis leku lub diety nie czeka już na przeliczenie dodatkowych informacji w objawach gastrycznych. Aplikacja robi to w tle i tylko dla zwierzaka, którego dotyczy zmiana.
- Przygotowanie na dużą bazę: aplikacja jest sprawdzana także na 25 000 wpisów.

## 0.59.2 — 18.12.2026
- Szybszy start: porządkowanie dodatkowych informacji w objawach gastrycznych sprawdzane jest w tle, a nie przy otwieraniu aplikacji.

## 0.59.1 — 18.12.2026
- Poprawka wydajności: od 0.58.2 aplikacja przy dużej liczbie wyników uruchamiała się i przełączała karty bardzo wolno. Rozpoznawanie sekcji wyników działa teraz wielokrotnie szybciej.

## 0.59.0 — 18.12.2026
- Stan zdrowia: wyniki poza normą w podziale na „powyżej normy” i „poniżej normy”, każdy w osobnym wierszu – nazwa, wynik ze strzałką i norma w równych kolumnach.
- Kartoteka PDF: podsumowanie stanu zdrowia jako tabela (badanie, parametr, wynik, norma); w każdym badaniu najpierw wyniki powyżej, potem poniżej normy.

## 0.58.2 — 18.12.2026
- Stały katalog parametrów: wyniki morfologii, biochemii, profilu tarczycowego, badania moczu i witaminy B12 trafiają zawsze do swojej sekcji – w Stanie zdrowia, w Wynikach, w terminach badań i w kartotece PDF.
- Naprawia np. cholesterol czy glukozę w „Profilu tarczycowym”, gdy w starszym imporcie wiersze trafiły do niewłaściwej grupy.

## 0.58.1 — 18.12.2026 (poprawka po opinii od użytkownika)
- Objawy gastryczne: w „Dodatkowych informacjach” zmiany leków i diety są od najnowszych, każda w osobnym wierszu.
- Wyniki: „Poza normą” i „Przypięte” to zwijane sekcje (jak w profilu zwierzaka). Stan zwinięcia jest zapamiętany osobno dla każdego zwierzaka.

## 0.58.0 — 18.12.2026
- Objawy gastryczne: w formularzu nowe pole „Zastosowano lek” (nazwa i dawka). Podany lek zapisuje się automatycznie jako lek jednorazowy w dniu objawu – trafia do historii leczenia i do kartoteki PDF.

## 0.57.0 — 18.12.2026 (na prośbę użytkownika)
- Objawy gastryczne: nowy objaw „Zmiana apetytu” (brak apetytu, zmniejszony, zwiększony, wybredność lub inne) – z licznikiem dni, historią, kalendarzem, wykresem i informacją o zmianach leków i diety, tak jak wymioty i biegunka.
- Leki: przycisk „+ Jednorazowo” zapisuje lek podany raz (nazwa, dawka, data i godzina). Wpis trafia od razu do historii leczenia z oznaczeniem „podanie jednorazowe”.
- Kartoteka PDF: pod lekami nowa sekcja „Dodatkowe leki podane w ciągu tygodnia” z lekami podanymi jednorazowo.

## 0.56.2 — 17.12.2026 (poprawka po opinii od użytkownika)
- Skala bristolska: podsumowanie w jednym wierszu (cztery kafelki z liczbą), w legendzie dopisany „luźny” przy kolorze pomarańczowym.
- Ten sam widok skali bristolskiej (dni, tygodnie, podsumowanie) jest teraz w Statystykach kuwety w profilu zwierzaka.
- Wyniki: przesunięcie palcem w lewo lub w prawo (poza obszarem wykresu) pokazuje ten sam parametr u następnego lub poprzedniego zwierzaka. Zwierzaki bez wyników dla tego parametru są pomijane.

## 0.56.1 — 16.12.2026
- Skala bristolska: biegunki (typ 7) liczone osobno – w podsumowaniu z 30 dni i jako czerwona część słupków tygodniowych, w tych samych kolorach co kropki na siatce dni.

## 0.56.0 — 16.12.2026 (na prośbę użytkownika)
- Wyniki → Kał (skala bristolska): nowy, czytelny widok zamiast wykresu liniowego.
- Widok „Dni”: siatka 14 dni × typy 1–7. Każde wypróżnienie to kropka w kolorze grupy (twardy, norma, luźny, biegunka), cyfra pokazuje, ile razy tego dnia.
- Dotknięcie dnia pokazuje jego wpisy z godziną; dotknięcie wpisu otwiera formularz do poprawki.
- Widok „Tygodnie”: słupki z liczbą wypróżnień i udziałem twardych, w normie i luźnych.
- Na górze podsumowanie z ostatnich 30 dni.

## 0.55.2 — 16.12.2026 (poprawka po opinii od użytkownika)
- Leki: nowa jednostka dawki „opisowa” – dawkę można wpisać słowami, np. „1/3 małej strzykawki”.
- Leki dodane w starszych wersjach z dawką opisową otwierają się w tym trybie, więc można poprawić np. literówkę.
- Dawka opisowa nie pozwala monitorować zużycia – do tego potrzebna jest liczba i jednostka (szt, ml, g).

## 0.55.1 — 16.12.2026 (poprawka po opinii od użytkownika)
- Kał: zapisany wpis można poprawić w całości, także godzinę. Dotknięcie wpisu w dzienniku kuwety (albo „Edytuj wpis” w szczegółach) otwiera formularz kału z przyciskiem „Usuń”.

## 0.55.0 — 15.12.2026
- Najbliższe do podania: godzina i „jutro, za…” nie łamią się już w kilku wierszach.
- Zapis „wszystkie” tylko wtedy, gdy lek dostają wszystkie zwierzaki. W pozostałych przypadkach (także w powiadomieniu) są wymienione imiona.
- Objawy gastryczne i behawioralne: dotknięcie objawu w profilu otwiera formularz do poprawki, z przyciskiem „Usuń”. Odstępy między epizodami przeliczają się same.
- Ciemny motyw: przygaszone kolory szachownicy moczu.
- Spójne nazwy w Wynikach: „Badania obrazowe”, „Badanie moczu – szachownica”, „wyniki” zamiast „pomiarów” przy parametrach.
- Klikalne objawy mają strzałkę „›”, jak inne pozycje, które coś otwierają.

## 0.54.0 — 15.12.2026 (na prośbę użytkownika)
- Leki: nowa karta „Najbliższe do podania” – najbliższa pora i leki wszystkich zwierzaków na tę godzinę.
- Kartę można zwinąć, a listę pogrupować po zwierzakach albo po lekach.
- Powiadomienia o lekach: jedno na każdą porę podawania, 5, 10, 15, 20 lub 30 minut wcześniej. Włączasz je przełącznikiem na karcie.
- W powiadomieniu: lista leków z dawkami i imionami oraz przycisk „Podane, zamknij”. Dotknięcie otwiera kartę Leki.
- Poprawiony opis objawów gastrycznych w trybie pomocy i w pustej sekcji (wymioty i biegunki).

## 0.53.0 — 15.12.2026 (na prośbę użytkownika)
- Powitanie przy pierwszym uruchomieniu: cztery krótkie ekrany o tym, czym jest aplikacja, skąd biorą się dane, gdzie są przechowywane i jak włączyć pomoc. Na końcu przycisk „+ Zwierzak”.
- Powitanie można obejrzeć ponownie: Dane → O aplikacji → „Pokaż powitanie”.
- Puste sekcje (m.in. objawy, dieta, fizjoterapia, do zrobienia, stan zdrowia, historia, leki) pokazują krótką podpowiedź, do czego służą, i przycisk pierwszego wpisu. Podpowiedź znika po dodaniu danych.
- Pulpit: przycisk trybu pomocy „?” stoi teraz przed „Postaw kotkom karmę”.

## 0.52.0 — 15.12.2026 (na prośbę użytkownika)
- Tryb pomocy: znak „?” w nagłówku każdej karty i profilu zwierzaka. Po jego dotknięciu przy elementach ekranu pojawiają się kółka „?”.
- Dotknięcie kółka rozwija pod elementem krótkie objaśnienie, do czego służy sekcja lub przycisk.
- „Gotowe” albo systemowe „wstecz” wyłącza tryb pomocy.

## 0.51.0 — 14.12.2026
- Profil: jeden wspólny kalendarz objawów na końcu sekcji „Objawy behawioralne”. Objawy gastryczne są oznaczone kółkami, behawioralne – trójkątami w kolorze rodzaju. Dotknięcie dnia pokazuje wszystkie objawy z tego dnia. Gdy sekcja behawioralna jest ukryta, kalendarz jest pod objawami gastrycznymi.
- Objawy behawioralne: nowe pole „Od ostatniego epizodu” (jak „Od ostatnich wymiotów”), pod nim rodzaj ostatniego objawu.
- Kolejność w objawach behawioralnych: epizody i kafelki, ostatnie wpisy, ocena świądu, wspólny kalendarz.
- Przyciski dodawania w jednym stylu: „+ Lek”, „+ Zwierzak”, „+ Wpis”, „+ Skan”, „+ Wynik”, „+ Własne przypomnienie”…
- Ustawienia przypomnień: podpowiedź mówi o zdrowiu kota lub psa.

## 0.50.1 — 14.12.2026 (poprawka po opinii od użytkownika)
- Profil: po rozwinięciu sekcji jej tytuł zostaje w miejscu (wcześniej przeskakiwał w dół).
- Większe trójkąty ▸ / ▾ przy zwijanych sekcjach.

## 0.50.0 — 14.12.2026
- Objawy behawioralne: przycisk „+ Objaw” w nagłówku, jak w objawach gastrycznych. Otwiera listę wszystkich rodzajów; kafelki zostają jako skróty. Ukrywanie rodzajów jest pod sekcją.
- Godzinę objawu wybiera się zegarem, tak jak przy kale i lekach.
- Profil: wszystkie sekcje są domyślnie rozwinięte. Zwijać można teraz także „Do zrobienia” i „Terminy badań”.
- Dane: ekran podzielony na grupy – Import, Kopia i współpraca, Wygląd, O aplikacji – z jednakowymi nagłówkami.
- Po zapisie objawu, kału, pomiaru, oceny świądu, zadania i formularza FCEAI/FIBDAI można go cofnąć („Cofnij” w komunikacie).
- Formularze w oknach podświetlają na czerwono pole z błędem (np. brak nazwy leku, niezaznaczona godzina). Podświetlenie znika po poprawieniu pola.

## 0.49.0 — 13.12.2026
- Objawy behawioralne: kalendarz miesiąca jak przy objawach gastrycznych – kolorowe kropki rodzajów, legenda, dotknięcie dnia pokazuje zdarzenia z godziną i szczegółami.
- Historia objawów behawioralnych podzielona na rodzaje, ze zwijanymi sekcjami (domyślnie zwinięte).

## 0.48.3 — 13.12.2026 (poprawka po opinii od użytkownika)
- Okna formularzy (np. dodawanie leku, przypomnienia, objawu): komunikat o brakującym lub błędnym polu pojawia się teraz na samym formularzu, w czerwonej ramce u góry. Wcześniej był za oknem i nie dało się go przeczytać.

## 0.48.2 — 13.12.2026
- Dane → O aplikacji: większy nagłówek. „Podręcznik użytkownika” i „Polityka prywatności” są obok siebie, w jednej linii.
- Nowy opis aplikacji – o kotach i psach – z linkiem do oceny w sklepie Google Play.
- Pod przyciskiem wsparcia: adres do uwag i pomysłów (kitkuapp@gmail.com, dotknięcie otwiera pocztę) oraz liczba ulepszeń aplikacji po uwagach użytkowników.

## 0.48.1 — 13.12.2026 (na prośbę użytkownika)
- Objawy behawioralne: nowy kafelek „Inne…” do wpisania własnego objawu (np. agresja wobec drugiego kota), z czasem trwania i notatką.
- Wpisane wcześniej własne objawy są podpowiadane przy kolejnym zapisie.

## 0.48.0 — 12.12.2026 (na prośbę użytkownika)
- Profil zwierzaka: nowa sekcja „Objawy behawioralne”, domyślnie pod Objawami gastrycznymi.
- Kot: mocz i kał poza kuwetą, znakowanie moczem, wylizywanie / wygryzanie, epizody falującej skóry, nocne miauczenie.
- Pies: lizanie łap, drapanie się, potrząsanie głową, załatwianie się w domu, nocny niepokój, wycie przy rozłące.
- Kafelek otwiera krótki formularz: data i godzina oraz szczegóły zależne od rodzaju (miejsce, czas trwania, wyzwalacz, okolica ciała) i notatka.
- Pod kafelkami: zdarzenia z ostatnich 14 dni, liczba z 30 dni i ostatnie wpisy z historią.
- Ocena świądu 0–10 (u kota lizanie i drapanie osobno) trafia na wykres jako pomiar domowy.
- „Rodzaje…” ukrywa nieobserwowane zdarzenia. Sekcję można też przesunąć lub ukryć w ustawieniach sekcji profilu.
- Kartoteka PDF zawiera objawy behawioralne z ostatnich 30 dni.

## 0.47.0 — 12.12.2026 (na prośbę użytkownika)
- Profil zwierzaka: sekcja „Pomiary domowe” (wcześniej „Pomiary domowe – szybki wpis”) jest teraz na górze, nad Stanem zdrowia.
- Nowa opcja „Ustaw kolejność i widoczność sekcji…” pod sekcjami profilu. Strzałki zmieniają kolejność, a pole wyboru ukrywa nieużywane sekcje.
- Ustawienie dotyczy wszystkich zwierzaków na tym telefonie. Nie zmienia danych ani widoku u współopiekunów.

## 0.46.0 — 09.12.2026
- Import: opisowy rozmaz krwi (np. z Vetlab) jest zapisywany jako pełny opis – z barwieniem, oceną krwinek, wzorem białokrwinkowym i komentarzem. Procenty z rozmazu nie tworzą osobnych wykresów.
- Wyniki → Wszystkie parametry: na końcu sekcji morfologii jest pozycja „Rozmazy krwi”. Otwiera listę opisów od najnowszych. Dotknięcie rozwija cały opis, „Otwórz wpis” prowadzi do badania.

## 0.45.1 — 08.12.2026
- Dalsze zmniejszenie aplikacji dzięki dodatkowej optymalizacji kodu i zasobów.

## 0.45.0 — 08.12.2026
- Aplikacja jest mniejsza i szybciej się uruchamia – kod jest teraz optymalizowany przy budowaniu wersji sklepowej.

## 0.44.0 — 08.12.2026
- Wyniki: pod wykresem stosunku białko/kreatynina (UPC) są przedziały interpretacji – osobno dla kota (zakres wątpliwy 0,2–0,4) i psa (0,2–0,5).
- Import zapamiętuje wyjaśnienia pod wynikiem z wydruku laboratorium (np. przedziały T4, ocena współczynnika K). Pokazują się pod wykresem danego parametru.
- Norma podana samodzielnie pod wynikiem (np. „>24” przy stosunku Na/K) jest teraz odczytywana.
- Nagłówek kolejnej strony wydruku nie trafia już do wyników.

## 0.43.3 — 08.12.2026
- Wykres T4 całkowitej u kota: zakres wątpliwy to teraz 2,5–4,0 µg/dl.
- Pod wykresem jest pełna interpretacja wyniku według laboratorium (od < 1,0 do > 4,0 µg/dl).

## 0.43.2 — 08.12.2026
- Kartoteka PDF: nowa sekcja „Do zrobienia” z niezrobionymi zadaniami z profilu (zaległe wyróżnione) i zaplanowanymi wizytami.

## 0.43.1 — 08.12.2026
- Import: nowy wydruk Vetlab z kilkoma badaniami na jednej stronie jest czytany poprawnie.
- Stosunek białko/kreatynina (UPC) ma właściwą nazwę i normę dla gatunku podaną pod wynikiem (kot < 0,6, pies < 0,3).
- Wyniki biochemii pod „Uwagami” trafiają do wyników, a nie do interpretacji.
- Data badania jest brana z „Daty przyjęcia materiału”. Podpisy wykonujących badanie nie trafiają już do interpretacji ani do pola lekarza.

## 0.43.0 — 08.12.2026 (na prośbę użytkownika)
- Karta „Wykresy” nazywa się teraz „Wyniki”.
- Nowy przycisk „Wyniki badań obrazowych”: USG, RTG, tomografia i echo serca od najnowszych, z wnioskami z opisu. Dotknięcie otwiera wpis.
- Ciśnienie skurczowe nie powtarza się w Pomiarach domowych – domowe odczyty są na wspólnym wykresie, oznaczone fioletową kropką.
- Pomiary nerek z opisów USG nie tworzą już wykresów (zostają w opisie badania).

## 0.42.0 — 08.12.2026
- Opisy badań (USG, echo serca, RTG, TK, stomatologia) można oznaczyć polem „Wynik OK” – przy imporcie i w edycji wpisu.
- Tak oznaczony opis jest w Stanie zdrowia liczony jako w normie, bez przypadkowego fragmentu opisu wśród nieprawidłowości.

## 0.41.0 — 08.12.2026
- Profil zwierzaka: nowy przycisk „Eksportuj kartotekę do PDF”. Plik ułatwia przekazanie informacji nowemu lekarzowi.
- Kartoteka zawiera dane podstawowe (z wagą i chipem), podsumowanie stanu zdrowia, notatki, dietę i przyjmowane leki.
- Z ostatnich 30 dni: wypróżnienia (liczba, odstępy, skala bristolska, krew i śluz), mocz oraz wymioty i biegunki z datami.
- Po zapisaniu pliku można go od razu wysłać albo otworzyć.

## 0.40.2 — 07.12.2026
- Wykresy: systemowy przycisk lub gest „wstecz” przy oglądaniu wykresu wraca do listy parametrów, zamiast zamykać aplikację.

## 0.40.1 — 07.12.2026
- Tryb współpracy: nagłówek pliku innej osoby to teraz „Plik współopiekuna”.
- Import: usunięta zbędna ramka z opisem wyboru plików PDF.

## 0.40.0 — 07.12.2026 (na prośbę użytkownika)
- Wykresy: pomiary domowe (waga, oddechy, ciśnienie, tętno, ocena bólu, formularze FCEAI/FIBDAI wypełnione samodzielnie) mają fioletowe kropki. Wyniki od weterynarza i wpisy z wizyt są zielone. Pod wykresem z oboma rodzajami jest legenda.
- Pomiar domowy poza normą ma kolor odchylenia i fioletową obwódkę.
- Pod przyciskami pomiarów domowych jest informacja o oznaczeniu na wykresach.
- Formularz nowego wpisu ma u góry opis: służy do ręcznego wpisania informacji z wizyty u weterynarza.
- Tryb współpracy: zamiast „współpracownik” jest „opiekun”, np. „Dodaj kolejnego opiekuna”.

## 0.39.1 — 07.12.2026
- Wykresy: parametry w sekcjach wyników znów są ułożone alfabetycznie. Morfologia zostaje w kolejności wydruku analizatora.

## 0.39.0 — 07.12.2026 (na prośbę użytkownika)
- Wykresy: nowa szachownica badania moczu. Pokazuje wyniki opisowe bez norm: barwę, przejrzystość, pasek (krew, ketony, glukoza…) i osad (bakterie, kryształy, nabłonki, wałeczki, śluz).
- Każde pole ma kolor poziomu: brak, śladowe, nieliczne, umiarkowane, liczne (z „!”). Różne zapisy laboratoriów („-”, „neg.”, „0–3 w pw”, „+2”, „nieliczne”) są sprowadzone do tej samej skali.
- Kryształy mają literę rodzaju (S – struwity, Sz – szczawiany, M – moczany). Dotknięcie pola pokazuje oryginalny zapis i otwiera wpis. Przełącznik „Tylko z odchyleniami” zostawia parametry z wynikiem od „nieliczne” w górę.
- Wyniki paska zapisane z plusami (np. „+3 (250 RBC/µl)”, „+2 100 mg/dl”) są czytane jako opis, a białko z takiego zapisu – jako g/l.

## 0.38.11 — 07.12.2026
- Wykres T4 całkowitej u kota: zakres wątpliwy 3–4 µg/dl jest zaznaczony jaśniejszym odcieniem zielonego pasa normy, z podpisem.

## 0.38.10 — 07.12.2026
- Folder z wynikami: pliki pominięte samoczynnie (wszystkie wizyty już w historii, np. kopia pod inną nazwą) nie są już liczone w „Przeczytaj ponownie pominięte pliki”. Przycisk dotyczy tylko plików odrzuconych lub usuniętych z listy.
- Ciśnienie skurczowe: norma 110–150 mmHg, także dla pomiarów zapisanych wcześniej z domyślną normą.

## 0.38.9 — 07.12.2026
- BUN (także „BUN (Azot mocznika)”) w mmol/l jest przeliczany na mg/dl (× 2,8). Kwas moczowy (UA) w µmol/l – na mg/dl (÷ 59,48). Każdy z nich ma teraz jeden wykres.
- Wpisy z pliku: nowy przycisk „Zmień przypisany plik” pozwala poprawić błędnie wybrany plik. Przy kilku plikach o tej samej nazwie pokazuje listę z podfolderem i rozmiarem, można też wskazać inny plik. Zmiana dotyczy tylko tego wpisu i można ją cofnąć.

## 0.38.8 — 07.12.2026
- Import badania moczu: wyniki paska i osadu wpisane w „Uwagach” (np. „PRO - ślad”, „GLU - negatywny”, „WBC: 0/wpw”) są zapisywane jako osobne wyniki: białko, glukoza, ketony, urobilinogen, bilirubina, krew oraz osad (leukocyty, erytrocyty, bakterie, kryształy, nabłonki).
- „Gęstość względna” to ten sam parametr co „Ciężar właściwy” – jeden wykres, bez jednostki g/ml.

## 0.38.7 — 07.12.2026
- Wykresy wyników badań: nad kropką ostatniego wyniku jest jego data, więc od razu widać, kiedy było ostatnie badanie.

## 0.38.6 — 07.12.2026
- Przeliczanie jednostek działa także wtedy, gdy nazwa lub jednostka w PDF zawiera niewidoczne znaki (twarde spacje, litery z innych alfabetów), np. TT4 w ng/ml.

## 0.38.5 — 07.12.2026
- Przeliczanie jednostek (np. TT4 w ng/ml → T4 całkowita w µg/dl) działa także dla wpisów przyjętych od współpracownika ze starszą wersją aplikacji, na wykresach i przy wyświetlaniu wyników.

## 0.38.4 — 07.12.2026
- Folder z wynikami: plik po zmianie nazwy jest rozpoznawany także po rozmiarze oraz po dniach wizyt (np. kartoteka z samymi opisami). Wpisy przestawiają się na nową nazwę, a do listy trafiają tylko wizyty, których naprawdę nie było.
- „Wskaż plik…” przy wpisie zapamiętuje wybór dla wszystkich wpisów z tego samego pliku.
- Nowy przycisk „Przeczytaj ponownie pominięte pliki” – pliki wcześniej odrzucone lub pominięte są sprawdzane jeszcze raz.

## 0.38.3 — 06.12.2026
- Folder z wynikami: po zmianie nazwy pliku „Sprawdź folder” rozpoznaje go po wizytach już zapisanych w historii. Wpisy przestawiają się na nową nazwę, więc „Otwórz plik” działa dalej, bez duplikatów.

## 0.38.2 — 06.12.2026
- Wyniki we wpisie: dłuższe opisy (np. opis USG w jednym pliku z badaniami krwi) są pokazywane pod nazwą, na całą szerokość, a nie w wąskiej kolumnie litera pod literą.
- Kody pól z kartoteki przychodni (np. „OPIS_ZM_US”) i zbędne nawiasy są usuwane z opisu.

## 0.38.1 — 06.12.2026
- T4 całkowita w ng/ml jest przeliczana na µg/dl (1 µg/dl = 10 ng/ml), razem z normą.
- Albuminy, globuliny i białko całkowite w g/dl są przeliczane na g/l także przy innych nazwach (Albumina, ALB, TP).
- BUN w mmol/l jest przeliczany na mg/dl (× 2,8).
- Wykresy: gdy normy różnią się między laboratoriami, zielony pas normy zmienia wysokość – przy każdym wyniku jego własna norma.
- Wyniki typu „< 0,5 < µg/dl 1 4” zapisane z bardzo małymi odstępami są teraz odczytywane jako wartość z jednostką i normą, także we wpisach już zapisanych.

## 0.38.0 — 06.12.2026
- Wykresy: parametry moczu podane przez laboratorium razem z biochemią trafiają do sekcji „Badanie moczu”. „Białko całkowite” z krwi zostaje w biochemii.
- Stosunek białko/kreatynina ma nowe nazwy: „Białko/Kreatynina: Białko”, „Białko/Kreatynina: Kreatynina” i „Białko/Kreatynina: Wynik”.
- Białko z paska w badaniu ogólnym moczu to osobny wykres „Białko (badanie ogólne moczu)” w g/l. Wyniki podane tylko plusami są przeliczane umownie: ujemne 0, ślad 0,15, + 0,3, ++ 1, +++ 3, ++++ 20 g/l. Wartości w mg/dl są przeliczane na g/l.

## 0.37.2 — 06.12.2026
- Wykresy: w sekcji „Morfologia krwi” są tylko parametry morfologii. Wyniki biochemiczne podane przez analizator w jednej tabeli z morfologią (ALT, ALP, białko, cholesterol, fruktozamina…) trafiają do biochemii.

## 0.37.1 — 06.12.2026
- Wykresy: liczby komórek z jednostką zapisaną niepełnie lub z błędem odczytu („G/”, „GI”, „G/I”) trafiają na ten sam wykres co wyniki w 10⁹/l.
- W sekcji „Profil tarczycowy” są tylko parametry tarczycowe (T4, fT4, TSH). Pozostałe wyniki z takiego badania trafiają do biochemii.

## 0.37.0 — 06.12.2026
- Import: aplikacja rozpoznaje wyniki badań histopatologicznych i cytologicznych z laboratorium (np. po usunięciu guzka).
- Tytuł wpisu to rodzaj badania i przedmiot badania. Rozpoznanie trafia do interpretacji, a komentarz i nazwisko patologa do opisu. Stałe pouczenia laboratorium są pomijane.
- Data wpisu to data zlecenia, czyli pobrania materiału. Nowa kategoria „Histopatologia / cytologia” (bez przypomnień o terminie).

## 0.36.1 — 06.12.2026
- Folder z wynikami: kilka identycznych kopii tego samego pliku w różnych podfolderach jest rozpoznawanych jako plik już zaimportowany.
- Pliki, w których wszystkie wizyty są już w historii, nie trafiają na listę importu. Pliki odrzucone lub usunięte z listy nie wracają przy kolejnym sprawdzeniu folderu.

## 0.36.0 — 06.12.2026 (na prośbę użytkownika)
- Wpisy z pliku: przycisk „Otwórz plik ↗” przy źródle otwiera oryginalny PDF lub zdjęcie z folderu z wynikami. Przy kilku plikach o tej samej nazwie aplikacja pyta raz i zapamiętuje wybór.
- Folder z wynikami: widać nazwę folderu, liczbę plików i godzinę ostatniego sprawdzenia. Po sprawdzeniu pojawia się podsumowanie: ile plików jest już w historii, ile nowych.
- Pliki są rozpoznawane po nazwie i rozmiarze. Nowy wynik zapisany pod starą nazwą nie jest już pomijany, a przeniesienie plików do innego folderu niczego nie dubluje.
- Nowa opcja „Sprawdzaj przy uruchomieniu”: nowe pliki pojawiają się na Pulpicie z przyciskiem „Przejrzyj”. Nic nie zapisuje się samo.

## 0.35.1 — 06.12.2026
- Profil: przycisk „+1 Mocz” nazywa się teraz „+ Mocz” i ma krótki opis: dotknięcie od razu dolicza jedno oddanie moczu dziś, z możliwością cofnięcia.

## 0.35.0 — 05.12.2026 (na prośbę użytkownika)
- Pomiary domowe: nowe formularze FIBDAI (kot) i CIBDAI (pies) do oceny aktywności nieswoistego zapalenia jelit przez opiekuna, bez wyników badań.
- 6 pytań po 0–3 pkt: aktywność, apetyt, wymioty, konsystencja kału, częstość oddawania kału i utrata masy ciała. Wynik: 0–3 objawy nieistotne klinicznie, 4–5 łagodny, 6–8 umiarkowany, 9 i więcej ciężki przebieg.
- Podpowiedzi z danych z ostatnich 3 tygodni: wymioty, skala bristolska, krew/śluz i liczba wypróżnień dziennie z wpisów „+ Kał”, utrata masy od poprzedniego formularza. W CCECAI aplikacja podpowiada teraz też częstość oddawania kału.

## 0.34.2 — 05.12.2026
- Profil: dotknięcie numeru chipa kopiuje go do schowka.
- Pulpit i lista zwierzaków: „Zaległe” tylko po terminie. Zadania i badania z terminem w najbliższych dniach mają żółty znacznik „Wkrótce”.

## 0.34.1 — 05.12.2026 (na prośbę użytkownika)
- Profil: pola „+ Kał” i „+1 Mocz” mają zawsze tę samą wysokość.
- Historia objawów gastrycznych: sekcje Wymioty i Biegunka są domyślnie zwinięte – dotknij nagłówka, aby je rozwinąć.

## 0.34.0 — 05.12.2026
- Wykresy: przy liczbach komórek (WBC, NEU, LYM, MON, EOS, BAS, PLT, RBC, retikulocyty) jednostka „g/l” zapisana małą literą jest traktowana jak G/l (10⁹/l), więc wyniki z różnych laboratoriów trafiają na jeden wykres.
- Nowy przycisk „Połącz z innym parametrem…” pod listą pomiarów: dołącza wykres do właściwego parametru, także z przelicznikiem (× 1000, ÷ 1000). Kolejne wyniki trafiają już na wspólny wykres, a połączenie można rozłączyć.

## 0.33.0 — 05.12.2026 (na prośbę użytkownika)
- Tryb współpracy (Dane): wspólne dane z innymi opiekunami przez folder na dysku. Każda osoba ma własny plik – aplikacja zapisuje do niego tylko Twoje zmiany, a pliki współpracowników tylko czyta i scala.
- Pliki współpracowników są wczytywane przy otwarciu, przy powrocie do aplikacji, co 15 minut i po „Odśwież teraz”. Przy zmianie tego samego wpisu zostaje nowsza wersja.
- Wykresy: nowy pomiar domowy „Mocz (razy/dzień)” – słupki z liczbą oddań moczu w każdym dniu.
- Profil zwierzaka: przycisk „Odstępy i dziennik” nazywa się teraz „Statystyki”. Sekcja „Wykresy” ma trzy opcje: „Kał (odstęp w h)”, „Kał (skala Bristolska)” i „Mocz”.

## 0.32.0 — 04.12.2026 (na prośbę użytkownika)
- Kał i mocz: dotknięcie karty z porównaniem miesięcy pokazuje średni odstęp dla wszystkich 30-dniowych okresów od początku zapisów.
- Dziennik kuwety nie jest już ograniczony do 14 dni – „Pokaż wcześniejsze dni” dokłada kolejne.
- Wykresy: „Witamina B12” i „B12” (oraz warianty nazwy kwasu foliowego) to jeden parametr; jednostki G/l, 10⁹/l i 10³/µl (oraz T/l, 10¹²/l, 10⁶/µl) są traktowane jako te same.
- Import wyników: poprawnie odczytywane są zapisy typu „< 0,1 < U/l” (np. GGTP, GGT, TBA) oraz wartości sklejone z jednostką („31157,0µmol/l”).
- Wyniki wizyty pokazują domyślnie wszystkie pozycje; przycisk „Ukryj prawidłowe” zostawia tylko te poza normą.
- Dotknięcie punktu na wykresie otwiera wpis (wizytę), z którego pochodzi wynik.

## 0.31.6 — 03.12.2026 (na prośbę użytkownika)
- Kalendarz i kalendarz objawów gastrycznych nie pokazują już kropek wpisów kału i moczu (ani oceny kału) – zostają biegunka i wymioty.

## 0.31.5 — 03.12.2026 (na prośbę użytkownika)
- Karta Leki nie pokazuje już historii diet – zakończone diety są w profilu zwierzaka (Dieta → archiwum diet).

## 0.31.4 — 03.12.2026 (na prośbę użytkownika)
- Wpisy kału i moczu nie pojawiają się już w „Ostatnich wpisach” na Pulpicie ani w historii profilu – są w dzienniku kuwety (Kał i mocz) i na wykresach.

## 0.31.3 — 03.12.2026
- Import wyników: poprawnie odczytywane są wyniki z laboratoriów zapisujących normę ze spacjami („1 - 4”) i znacznik H/L na końcu wiersza – wartość, jednostka i norma trafiają na wykresy.
- Nazwy morfologii typu „NEU %”, „MONO”, „BASO” są ujednolicane z innymi laboratoriami, a hematokryt w l/l przeliczany na %.

## 0.31.2 — 03.12.2026
- Profil: zwinięte sekcje leżą bliżej siebie, bez dużych pustych odstępów.

## 0.31.1 — 03.12.2026
- Nowa kolejność przycisków w dolnym menu: Pulpit, Zwierzaki, Wykresy, Leki, Kalendarz, Dane.

## 0.31.0 — 03.12.2026 (na prośbę użytkownika)
- Wykresy: na górze parametry poza normą pogrupowane w sekcje, pod nimi „Wszystkie parametry” i skrót do ostatnio oglądanego parametru danego zwierzaka. Dotknięcie parametru otwiera sam jego wykres; „← Lista parametrów” wraca.
- „Wszystkie parametry” otwierają się ze zwiniętymi sekcjami. Kał, biegunka i wymioty są „poza normą” tylko przy nieprawidłowości w ostatnich 2 tygodniach.
- Szybki wpis (kał, mocz, pomiary domowe) przeniesiony do profilu zwierzaka jako zwijana sekcja; pomiary domowe dodaje się w małym oknie. Wymioty i biegunka – w Objawach gastrycznych.
- Profil: nowa kolejność sekcji (stan zdrowia, objawy gastryczne, szybki wpis, dieta, fizjoterapia, do zrobienia, terminy, historia). Sekcje można zwijać – aplikacja pamięta to dla każdego zwierzaka.
- Wizyta zaplanowana (data w przyszłości): formularz pokazuje tylko zwierzaka, datę i zaplanowane badania; opis, zalecenia i wyniki uzupełnia się po wizycie.

## 0.30.4 — 02.12.2026 (na prośbę użytkownika)
- Dziennik kuwety: przy każdym wpisie kału widać, ile czasu minęło od poprzedniego wypróżnienia.

## 0.30.3 — 01.12.2026 (na prośbę użytkownika)
- Pod przyciskami „+ Kał” i „+1 Mocz” linki zamienione na przyciski: „Odstępy i dziennik” oraz „Inny dzień”.
- Kalendarz objawów gastrycznych: wyraźniej rozróżnione kolory – biegunka ceglasta, wymioty żółte.
- Historia objawów gastrycznych pokazuje osobno wymioty i biegunkę.

## 0.30.2 — 01.12.2026 (poprawka po opinii od użytkownika)
- Kał i mocz: kafelki „Od ostatniego wypróżnienia” i „Średni odstęp” mają równą wysokość.
- Do średniego odstępu między wypróżnieniami wlicza się pierwsza biegunka danego dnia (kolejne biegunki tego dnia nadal są pomijane).

## 0.30.1 — 01.12.2026 (na prośbę użytkownika)
- Kał i mocz: średni odstęp między wypróżnieniami porównany dla ostatnich 30 dni, poprzednich 30 dni i jeszcze wcześniejszych, ze strzałkami trendu.
- Wykres kału można przesuwać wstecz przeciąganiem i powiększać suwakiem (od całej historii do 7 dni), jak wykresy wyników.

## 0.30.0 — 01.12.2026 (na prośbę użytkownika)
- Import zapisów kału, moczu, wymiotów i biegunki z pliku CSV albo Excel (.xlsx) – w zakładce Dane, z krótkim opisem wymaganego układu pliku.
- Przed zapisem widać podsumowanie i uwagi do nieczytelnych wierszy, a imiona z pliku przypisujesz do zwierzaków. Wpisy już zapisane są pomijane, a cały import można cofnąć.
- Kał można zapisać bez godziny (np. z importu) – takie wpisy nie wchodzą do liczenia odstępów.

## 0.29.1 — 01.12.2026 (poprawka po opinii od użytkownika)
- Poprawka: gdy aplikacja była otwarta przez północ, nadal traktowała poprzedni dzień jako „dziś” (domyślna data wpisów, licznik moczu, dziennik kuwety). Teraz data zmienia się sama.

## 0.29.0 — 01.12.2026 (na prośbę użytkownika)
- Kolejność zwierzaków ustawiasz sam w panelu Zwierzaki („Zmień kolejność”). Pulpit, Wykresy, Leki i przesuwanie profili trzymają się tej kolejności, a nie liczby badań do zrobienia.
- W profilu zwierzaka po przewinięciu imię zostaje przypięte u góry ekranu.
- Mocz: każde dotknięcie „+1 Mocz” dolicza kolejne oddanie w danym dniu, bez godziny. Liczbę z dowolnego dnia można poprawić.
- Kał i mocz można dopisać na inny dzień niż dzisiejszy („Inny dzień…”).
- Na wykresie wagi wyniki z zaimportowanych wypisów są lekko wyszarzone.

## 0.28.0 — 30.11.2026 (na prośbę użytkownika)
- Pomiary domowe są teraz na górze Wykresów, z szybkim wpisem: „+ Kał” (godzina, typ w skali bristolskiej, krew lub śluz) i „+1 Mocz” jednym dotknięciem.
- Nowy ekran Kał i mocz: czas od ostatniego wypróżnienia, średni odstęp z 14 dni (bez biegunek) w porównaniu z poprzednimi 14 dniami, ostrzeżenie przy wydłużających się odstępach, wykres i dziennik dni.
- Kał typu 7 zapisuje się też jako biegunka w objawach gastrycznych.
- W Wykresach i Lekach na górze zawsze widać imię i zdjęcie wybranego zwierzaka, także po przewinięciu. Wybór jest wspólny dla obu kart i nie wraca już do pierwszego zwierzaka.

## 0.27.0 — 29.11.2026 (na prośbę użytkownika)
- Nowe pomiary domowe: FCEAI u kotów i CCECAI u psów – wskaźniki aktywności przewlekłej enteropatii. Tło wykresu pokazuje stopień aktywności choroby.
- Wynik można wpisać od lekarza albo policzyć samodzielnie w formularzu z 9 pytaniami o ostatnie 3 tygodnie.
- Formularz podpowiada odpowiedzi z danych zwierzaka: wymioty i ocenę kału z ostatnich 3 tygodni, utratę masy od poprzedniego formularza oraz wyniki krwi nie starsze niż 3 miesiące.
- Ocena opiekuna ma na wykresie pustą kropkę; zapisane odpowiedzi można poprawić z poziomu wpisu.

## 0.26.0 — 29.11.2026 (na prośbę użytkownika)
- Objawy gastryczne: w profilu widać naraz ostatnie wymioty i ostatnią biegunkę, a kalendarz pokazuje, którego dnia co się działo.
- Rodzaje wymiotów: piana, trawa, po jedzeniu, przetrawione jedzenie, kłak albo inne (wpisywane ręcznie).
- Kolejne wymioty lub biegunka z tego samego dnia trafiają do wspólnego wpisu, np. „Wymioty: 2 razy (piana, kłak)”.
- Nowy pomiar domowy: kał w skali bristolskiej (1–7, norma 3–4) z krótkim opisem typów. Biegunka dodaje ocenę 7, a przy kilku wynikach jednego dnia wykres pokazuje ten najdalszy od normy.
- Leki z historii leczenia można edytować, a dodatkowe informacje w objawach gastrycznych same się aktualizują.

## 0.25.0 — 28.11.2026 (na prośbę użytkownika)
- Nowa sekcja **Objawy gastryczne** w profilu zwierzaka (pod dietą): zapis biegunki lub wymiotów z datą, liczbą razy w ciągu dnia i komentarzem.
- Kafelki „od ostatniej biegunki” i „od ostatnich wymiotów” pokazują, ile dni minęło od objawu.
- Przy zapisie aplikacja dopisuje odstęp od poprzedniego takiego objawu oraz zmiany leków z ostatnich 2 tygodni i diety z ostatniego miesiąca.
- Objawy trafiają do historii wpisów i na wykres w Pomiarach domowych; w profilu widać ostatni objaw, starsze są w historii objawów.

## 0.24.1 — 28.11.2026 (na prośbę użytkownika)
- Do zrobienia: dotknięcie zadania pozwala zmienić jego opis i termin (zmianę można cofnąć).

## 0.24.0 — 28.11.2026 (na prośbę użytkownika)
- Profil: nowa sekcja „Do zrobienia” – zadania i przypomnienia konkretnego zwierzaka (np. „USG nerek pod koniec grudnia”), dodawane przyciskiem „+ Zadanie”, odhaczane po wykonaniu. Nie zmieniają terminów badań.
- Terminy badań: dotknięcie badania pozwala ustawić, co ile badać tego zwierzaka (np. tarczyca co 6 miesięcy) albo wyłączyć badanie („nie dotyczy”). Stąd też „Pokaż w historii” i „Dodaj wpis”.
- Zaplanowana wizyta jest widoczna przy każdym badaniu, które obejmuje – także gdy jego termin jeszcze nie minął.
- Badanie: dotknięcie wyniku liczbowego (np. kreatyniny) otwiera jego wykres; edycja wyniku – ołówkiem.

## 0.23.0 — 26.11.2026 (na prośbę użytkownika)
- Ocena bólu kota: zamiast ekranu z ilustracjami wpisujesz w Wykresach wynik od 0 do 10 z aplikacji Feline Grimace Scale. Od 4/10 wynik jest poza normą.

## 0.22.2 — 25.11.2026 (na prośbę użytkownika)
- Profil: w sekcji Fizjoterapia, nad zabiegami, jest pole „Opis przypadku” – działa jak „Moje notatki”: można je edytować, nie trafia do historii.

## 0.22.1 — 25.11.2026
- Klawiatura nie zasłania już pól formularzy (np. numeru chipa przy dodawaniu zwierzaka) – ekran przesuwa się tak, by pole z kursorem było widoczne.

## 0.22.0 — 25.11.2026
- Pulpit: przy zaległym przypomnieniu jest przycisk „Przesuń” – przypomni ponownie za 1, 2, 3 albo 6 miesięcy. Każdy zaległy termin można przesunąć raz; nowy wpis z tym badaniem liczy termin od nowa.
- Przesunięty termin jest oznaczony w profilu zwierzaka i w opisie przypomnienia.

## 0.21.2 — 25.11.2026 (poprawka po opinii od użytkownika)
- Ocena bólu otwiera się jako zwykły ekran aplikacji – przycisk „Zapisz” jest zawsze nad dolnym paskiem i nie chowa się pod przyciskami telefonu.
- Skrót „Oceń ból z mimiki pyszczka” w profilu kota i w Wykresach.

## 0.21.1 — 25.11.2026 (poprawka po opinii od użytkownika)
- Ocena bólu: ekran mieści się nad paskiem nawigacji telefonu – przycisk „Zapisz” jest zawsze dostępny; krótszy komunikat o progu bólu.

## 0.21.0 — 25.11.2026 (na prośbę użytkownika)
- Nowy pomiar domowy dla kotów: „Ocena bólu (mimika)” według Feline Grimace Scale – 5 cech pyszczka (uszy, oczy, pyszczek, wąsy, głowa) z ilustracjami 0 / 1 / 2.
- Cechę, której nie widać, można pominąć (najwyżej 2) – wynik przeliczy się do skali 0–10.
- Wynik trafia na wykres; od 4/10 jest poza normą, a aplikacja przypomina o kontakcie z lekarzem weterynarii.

## 0.20.2 — 25.11.2026
- O aplikacji: pod linkiem do listy zmian jest link do podręcznika użytkownika.

## 0.20.1 — 24.11.2026 (na prośbę użytkownika)
- Wykresy: „Dodaj pomiar” jest teraz nad listą wcześniejszych pomiarów.
- Pomiary domowe: usunięte ciśnienie rozkurczowe (u kotów ocenia się głównie skurczowe). Wartości rozkurczowe z wypisów nadal są na wykresach.

## 0.20.0 — 24.11.2026
- Wykresy na osi czasu: punkty w odstępach zgodnych z datami, na osi lata (po przybliżeniu półrocza i kwartały).
- Domyślnie widać ostatnie 3 lata; gdy pomiary obejmują krótszy okres – wszystkie.
- Przeciągnięcie wykresu w lewo lub w prawo przesuwa widok w czasie; strzałki ‹ › w rogach pokazują, że są starsze lub nowsze pomiary.
- Suwak pod wykresem przybliża od „wszystko” do 3 miesięcy; „↺ Domyślny widok” wraca do 3 lat.

## 0.19.2 — 24.11.2026
- Wykresy: parametry morfologii w kolejności jak na wydruku z analizatora (WBC, BAS%, BAS, NEU%, NEU … PLT, MPV, PDW, PCT), pozostałe pod nimi alfabetycznie.

## 0.19.1 — 24.11.2026
- Wykresy: ten sam wynik zapisany w dwóch dokumentach z jednego dnia pokazuje się raz (bez nakładających się etykiet).
- Parametry podawane w % (np. NEU %) mają własny wykres, osobno od wartości bezwzględnych.
- Lista parametrów: bez pustych dopisków „też:”.

## 0.19.0 — 24.11.2026
- Wykresy: wykres od razu pod wyborem zwierzaka. Dotknięcie nazwy parametru otwiera wybór, strzałki ‹ › przechodzą do sąsiednich parametrów z tej samej grupy.
- Pod wykresem skróty: parametry poza normą w ostatnich wynikach i przypięte gwiazdką.
- „Wszystkie parametry” – lista z wyszukiwarką (także po innych nazwach, np. „hematokryt”), pogrupowana jak badania, z ostatnią wartością.
- Ten sam parametr z różnych laboratoriów (np. HCT i Hematokryt, PLT i Płytki krwi) oraz nazwy rozbite przy odczycie PDF trafiają na jeden wykres.

## 0.18.2 — 24.11.2026 (na prośbę użytkownika)
- Profil: „Archiwum diet” i „Historia fizjoterapii” przeniesione pod karty – przycisk dodawania w nagłówku nie łamie się już na wąskich ekranach.

## 0.18.1 — 23.11.2026
- Poprawka: po przesunięciu profilu na innego zwierzaka „Terminy badań” pokazywały daty poprzednio oglądanego zwierzaka.

## 0.18.0 — 23.11.2026 (na prośbę użytkownika)
- Wizyta z datą w przyszłości wymaga tylko tytułu. Gdy termin minie, jest wyróżniona w historii i na Pulpicie z prośbą o wyniki – „Uzupełnij” albo „Dodaj skan” (skan z tego dnia uzupełni ten wpis).
- Dieta: w profilu tylko trwające diety, zakończone w „Archiwum diet”. „Zakończ dietę” od razu przenosi ją do archiwum.
- Fizjoterapia przeniesiona z kategorii badań do profilu zwierzaka – sekcja pod dietą, z własną historią.
- Przesunięcie profilu w lewo lub w prawo przechodzi do kolejnego zwierzaka.
- Kategorie badań przy dodawaniu wpisu pogrupowane (krew i mocz, obrazowe, wizyty) i zajmują mniej miejsca.

## 0.17.0 — 23.11.2026 (na prośbę użytkownika)
- Ręczny wpis: osobne pola Opis i Zalecenia (zalecenia tworzą przypomnienia), wyniki wpisywane wierszami – z podpowiedzią parametru, jednostką, normą i strzałką poza normą. Badanie z wynikami wymaga co najmniej jednego wyniku. Wyniki trafiają na wykresy i do stanu zdrowia.
- Nowa kategoria: Fizjoterapia (opis zabiegów i zalecenia).
- Stan zdrowia: dotknięcie pozycji otwiera badanie, przy wartościach poza normą widać normę, a zalecenia typu „kontrola za 12 miesięcy” nie są liczone jako problem.
- Wybór zwierzaka ze zdjęciem i kolorem zwierzaka w tle (kalendarz, leki, wykresy, wpisy).
- Leki: sekcja „Historia diet” nad historią leczenia.

## 0.16.0 — 23.11.2026 (na prośbę użytkownika)
- Profil zwierzaka: sekcja „Dieta” (nazwa, od–do lub na stałe, reakcja na dietę). Po zakończeniu dieta przechodzi do historii.
- Wyszukiwanie w historii zwierzaka – w tytułach i opisach wpisów, na bieżąco podczas pisania.
- Historia podzielona na roczniki – kreska z rokiem na granicy lat.
- Po powrocie z otwartego wpisu profil wraca w to samo miejsce historii.

## 0.15.2 — 23.11.2026
- Lepszy import historii wizyt: opis badania klinicznego zachowuje podział na punkty, zawinięte zdania są sklejane, a wizyty z samymi załącznikami są pomijane.
- Poprawnie odczytywane wyniki, w których wartość jest sklejona z nazwą parametru (np. SAA), wyniki „w toku” są pomijane, a „Wartość” dostaje nazwę badania.
- Interpretacja wyniku przerwana podziałem strony nie gubi ostatniego zdania.

## 0.15.1 — 23.11.2026
- Nowa ikona aplikacji.
- Zakładka „Dane i ustawienia” – czytelniej rozdzielone sekcje przywracania kopii i wyglądu.

## 0.15.0 — 22.11.2026
- Normy badania moczu dla kotów i psów, gdy laboratorium ich nie podało: ciężar właściwy, pH, stosunek białko/kreatynina (z rozróżnieniem wartości granicznej i białkomoczu), erytrocyty i leukocyty w osadzie.
- Wyniki opisowe (glukoza, ketony, krew, bilirubina, bakterie, wałeczki, nabłonki, liczne kryształy) oznaczane jako nieprawidłowe, z normą słowną obok. Białko z paska u kota – tylko informacyjnie.
- Nieprawidłowe wyniki moczu trafiają do podsumowania stanu zdrowia.

## 0.14.0 — 22.11.2026 (na prośbę użytkownika)
- Ciemny motyw: przełącznik w zakładce Dane (sekcja „Wygląd”). Domyślnie aplikacja dopasowuje się do ustawień telefonu.

## 0.13.1 — 22.11.2026
- Lepszy import zeskanowanych kart wizyt: rozpoznawane sekcje „Opis badania”, „Zabiegi” i „Zastosowane leki” mimo ikon przy nagłówkach, a także data wizyty zaznaczona zakreślaczem.
- Tomografia wpisana w zabiegach oznacza wpis kategorią TK.

## 0.13.0 — 22.11.2026
- Profil zwierzaka: nowa sekcja „Stan zdrowia” – podsumowanie tworzone automatycznie z ostatnich wyników każdego badania (wartości poza normą, wnioski z badań obrazowych, na końcu badania w normie). Odświeża się samo po dodaniu nowych wyników.
- Pod podsumowaniem pole „Moje notatki” na własne uwagi o zdrowiu.

## 0.12.5 — 22.11.2026
- Import opisów tomografii komputerowej: rozpoznawane imię zwierzęcia, data i tytuł badania, lekarz opisujący i kierujący, a do wpisu trafia pełny opis i wnioski (bez stopek i stron z obrazami).
- Nowa kategoria badań: Tomografia komputerowa.

## 0.12.4 — 22.11.2026
- Kalendarz: dotknięcie nazwy miesiąca otwiera wybór miesiąca i roku.
- Kalendarz: usunięta karta „Terminy badań” – terminy są w profilach zwierzaków, a w widoku miesiąca nadal widać je jako kółka.
- Po powrocie z otwartego wpisu kalendarz pokazuje ten sam miesiąc, dzień i filtr.

## 0.12.3 — 22.11.2026
- Leki podawane co kilka dni: w oknie leku pole „Podawaj co … dni”, na liście informacja o następnej dawce, a zapasy liczą zużycie tylko w dni podania.

## 0.12.2 — 22.11.2026
- Sekcja Zapasy na karcie Leki pokazuje wszystkie monitorowane leki, niezależnie od wybranego zwierzaka, razem z informacją, kto je dostaje.

## 0.12.1 — 22.11.2026
- W przypomnieniu jednorazowym termin można ustawić wpisując „Za … miesięcy” – data przelicza się sama.

## 0.12.0 — 22.11.2026
- Zapasy leków: zaznacz „Monitoruj zużycie”, wpisz posiadaną ilość, a karta Leki pokaże, na ile dni wystarczy zapas. Zużycie liczone jest ze wszystkich zwierzaków, które dostają ten sam lek.
- Przypomnienie na Pulpicie i powiadomienie, gdy zapas leku kończy się w ciągu 7 dni.
- Dawka wpisywana jako liczba z jednostką (szt, ml, g).
- Nowy lek można dodać od razu kilku zwierzakom i o kilku godzinach.
- Podpowiedzi nazw leków już używanych (także przy literówce) – z dawką i jednostką.

## 0.11.6 — 20.11.2026
- Opisy badań USG importowane w całości, w akapitach, z kategorią „USG jamy brzusznej”.
- Poprawione rozpoznawanie imion i słów w wypisach, w których PDF rozdzielał wyrazy (np. „Zw ierzę”).

## 0.11.5 — 20.11.2026
- Uwaga o konsultacji częstotliwości badań z weterynarzem przeniesiona nad przypomnienia jednorazowe.
- W zakładce Dane przy numerze wersji link do listy zmian.

## 0.11.4 — 20.11.2026
- Przypomnienie o USG jamy brzusznej domyślnie co 12 miesięcy (wcześniej 6).
- W ustawieniach przypomnień uwaga, że częstotliwość badań warto ustalić z lekarzem weterynarii.

## 0.11.3 — 20.11.2026
- Przypomnienie o echu serca domyślnie co 12 miesięcy (wcześniej 24), zgodnie z zaleceniem corocznej kontroli kotów z ras predysponowanych i z łagodną kardiomiopatią.

## 0.11.2 — 19.11.2026
- Przy dodawaniu wpisu i imporcie nie trzeba już wybierać rodzaju (wizyta, badanie, telefon, pomiar domowy) — aplikacja ustawia go sama.

## 0.11.1 — 19.11.2026
- Profil zwierzaka: dotknięcie badania w „Terminach badań” pokazuje historię tylko z tym badaniem.

## 0.11.0 — 19.11.2026
- Import wypisów z gabinetu kardiologicznego: cały wynik echa serca zapisany w opisie wizyty, wywiad, waga, ciśnienie i zalecenia (np. kontrolne echo po 3–4 miesiącach).
- Imię z wypisu dopasowywane mimo drobnej różnicy w pisowni (np. Papaya ↔ Papaja).

## 0.10.6 — 19.11.2026
- Numer wersji rośnie automatycznie z każdym wydaniem (porządek przy publikacji w Google Play).

## 0.10.5 — 19.11.2026
- Polityka prywatności na stronie aplikacji (GitHub Pages), link w zakładce Dane.

## 0.10.4 — 18.11.2026
- Import kilku dużych kartotek naraz bez zawieszania aplikacji: zapis w tle, pliki czytane po kolei, lista wizyt pokazywana porcjami, przycisk usuwania duplikatów z listy.

## 0.10.3 — 17.11.2026
- Edycja i usuwanie przypomnień: zmiana nazwy i okresu, usuwanie własnych i domyślnych (z możliwością przywrócenia), edycja przypomnień jednorazowych.

## 0.10.2 — 17.11.2026
- Zwierzaki na Pulpicie i w zakładce Zwierzaki ułożone od tych, które najbardziej potrzebują badań.
- Terminy badań w profilu od zaległych do najodleglejszych.
- Leki pogrupowane według godziny podawania.

## 0.10.1 — 17.11.2026
- Nowe przypomnienie: pomiar ciśnienia co 6 miesięcy.

## 0.10.0 — 17.11.2026
- Przygotowanie do Google Play: nowy identyfikator aplikacji, Android 16, polityka prywatności.

## 0.9.2 — 17.11.2026
- Przypomnienia jednorazowe nie mnożą się po imporcie starszych kartotek; zamknięte można ukryć lub usunąć.

## 0.9.1 — 17.11.2026
- Ręczna poprawa zaimportowanych wyników: nazwa, wartość, jednostka, norma, dodawanie i usuwanie pozycji.
- Poprawny tytuł badania, gdy tabela zaczyna się na następnej stronie wypisu.

## 0.9.0 — 17.11.2026
- Psy obok kotów, z typowymi wartościami tętna, oddechów i ciśnienia dla psa.
- Przypomnienia jednorazowe z zaleceń w wypisie (np. „powtórzyć USG za miesiąc”) i po wynikach poza normą.

## 0.8.0 — 17.11.2026 (na prośbę użytkownika)
- Zdjęcia zwierząt z przesuwaniem i kadrowaniem.
- Ciśnienie skurczowe, rozkurczowe i tętno w pomiarach domowych i z wypisów.

## 0.7 — 17.11.2026
- Nowa zakładka Leki: godzina podawania, dawka, uwagi, daty oraz historia leczenia.
- Czytelniejszy dolny pasek nawigacji.

## 0.6 — 17.11.2026
- Nowa nazwa: KitkuApp, przycisk „Postaw kotkom karmę”.
- Przypomnienie o echu serca (co 24 miesiące) i własne przypomnienia.

## 0.5 — 17.11.2026 (na prośbę użytkownika)
- Odczyt skanów PDF i zdjęć wypisów (rozpoznawanie tekstu w telefonie).
- Pomiary domowe: oddechy w spoczynku, biegunka, wymioty; zwijane kategorie wykresów.
- Zakładka Dane z importem i kopią zapasową, dzwonek do ustawień przypomnień, do 6 zwierzaków widocznych bez przewijania.

## 0.4 — 16.11.2026
- Import zbiorczych wypisów z wieloma wizytami w jednym pliku.
- Jednostki wyników przeliczane na wspólne, dokładniejszy odczyt tabel z wynikami.

## 0.3 — 16.11.2026
- Pierwsza wersja: kalendarz badań z przypomnieniami, profile kotów z wiekiem, import wypisów PDF, wykresy wyników, kopia zapasowa na Dysku Google.
