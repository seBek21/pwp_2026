# Zadanie: problem komiwojażera (wersja uproszczona)

## Problem

Komiwojażer (wędrowny sprzedawca) musi odwiedzić **każde z 8 miast dokładnie raz** i **wrócić do miasta,
z którego wyruszył**. Chce przy tym przejechać jak najkrótszą drogę.

Brzmi prosto, ale to jeden z najsłynniejszych trudnych problemów informatyki
(*travelling salesman problem*, TSP). Liczba możliwych tras rośnie jak silnia:

| liczba miast | liczba różnych tras zamkniętych |
|---:|---:|
| 5 | 12 |
| 8 | 2 520 |
| 12 | ~20 milionów |
| 20 | ~6 · 10¹⁶ |

(dla *n* miast: (*n* − 1)! / 2, bo start można ustalić, a każdą trasę da się przejechać w dwie strony)

Dla 8 miast komputer sprawdzi wszystkie trasy w ułamku sekundy, ale już dla 20 miast trwałoby to lata.
Dlatego w praktyce używa się **heurystyk**: prostych reguł, które szybko dają *dobrą*, choć nie
zawsze *najlepszą* odpowiedź. W tym zadaniu zaimplementujesz najprostszą z nich.

## Dane

Miasta leżą na płaskiej mapie, współrzędne w kilometrach. Odległość między miastami to zwykła odległość
w linii prostej (euklidesowa).

| miasto | x | y |
|:---:|---:|---:|
| A | 10 | 10 |
| B | 80 | 15 |
| C | 45 | 85 |
| D | 90 | 70 |
| E | 20 | 60 |
| F | 55 | 40 |
| G | 30 | 30 |
| H | 70 | 90 |

W Pythonie wygodnie trzymać je w słowniku:

```python
cities = {
    "A": (10, 10), "B": (80, 15), "C": (45, 85), "D": (90, 70),
    "E": (20, 60), "F": (55, 40), "G": (30, 30), "H": (70, 90),
}
```

## Metoda najbliższego sąsiada

1. **Wylosuj** miasto startowe.
2. Z bieżącego miasta jedź do **najbliższego miasta, którego jeszcze nie odwiedziłeś**.
3. Powtarzaj krok 2, aż odwiedzisz wszystkie miasta.
4. **Wróć** do miasta startowego (ten odcinek też wlicza się do długości trasy!).

Przykład pierwszych kroków dla startu w A:

* z A najbliżej jest do G (≈ 28,3 km) → jedziemy do G,
* z G (nie licząc A, które już odwiedziliśmy) najbliżej jest do F (≈ 26,9 km) → jedziemy do F,
* … i tak dalej, aż do powrotu do A.

Wynik zależy od miasta startowego, dlatego metodę powtarza się **kilka razy z różnych losowych startów**
i wybiera najkrótszą znalezioną trasę.

## Do zrobienia

1. **Odległość.** Napisz funkcję `distance(a, b)`, która zwraca odległość między dwoma miastami
   (podanymi nazwami, np. `distance("A", "G")`).
2. **Długość trasy.** Napisz funkcję `tour_length(tour)`, która dla listy miast, np.
   `["A", "G", "F", ...]`, zwraca długość **zamkniętej** trasy (z powrotem do startu).
3. **Najbliższy sąsiad.** Napisz funkcję `nearest_neighbour(start)`, która zwraca trasę (listę miast)
   zbudowaną metodą najbliższego sąsiada z podanego miasta startowego.
4. **Iteracje.** Wykonaj **10 iteracji**: w każdej wylosuj miasto startowe, zbuduj trasę i policz jej
   długość. Wypisz wyniki w tabelce (numer iteracji, start, trasa, długość) i wskaż najkrótszą trasę.

### Dla chętnych

5. **Wykres.** Narysuj najkrótszą znalezioną trasę: miasta jako punkty z podpisami, trasa jako linia
   (pamiętaj o odcinku powrotnym).
6. **Pełne przeszukanie.** Dla 8 miast da się sprawdzić *wszystkie* trasy. Użyj
   `itertools.permutations`, znajdź najkrótszą trasę i porównaj ją z wynikiem z punktu 4. Czy metoda
   najbliższego sąsiada trafiła w optimum? Z ilu startów?
7. **Czas.** Zmierz (`time.perf_counter()`) czas pełnego przeszukania dla 6, 7, 8 i 9 miast (pierwsze
   miasta z listy). Oszacuj, ile trwałoby dla 15 miast.
8. **Ulepszenie.** Poszukaj w internecie heurystyki **2-opt** i spróbuj poprawić nią trasy z punktu 4.

## Wskazówki

* `math.dist(p, q)`: odległość euklidesowa między dwoma punktami.
* `random.choice(lista)`: losowy element listy; `random.seed(...)` daje powtarzalne losowanie.
* `min(kandydaci, key=funkcja)`: element, dla którego funkcja ma najmniejszą wartość, np. najbliższe
  miasto: `min(nieodwiedzone, key=lambda c: distance(biezace, c))`.
* Zbiór (`set`) jest wygodny do pamiętania nieodwiedzonych miast: `nieodwiedzone.remove(miasto)`.
* `matplotlib.pyplot`: `plt.plot(xs, ys, "o-")`, podpisy punktów: `plt.annotate(nazwa, (x, y))`.

## Do sprawdzenia

* Najkrótsza możliwa trasa ma długość **≈ 286,6 km**.
* Metoda najbliższego sąsiada, zależnie od miasta startowego, daje trasy od **≈ 286,6 km** do
  **≈ 410,7 km**.

## Pytania do zastanowienia

* Dlaczego wynik zależy od miasta startowego?
* Czy więcej iteracji zawsze daje lepszy wynik? Czy gwarantuje znalezienie optimum?
* Metoda najbliższego sąsiada jest „zachłanna” (*greedy*): w każdym kroku wybiera to, co najlepsze
  teraz. Wymyśl układ kilku miast, dla którego taka strategia wyraźnie się myli.
