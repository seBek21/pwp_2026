# Ćwiczenie 07 — Klasy

## 1. Obiekt, `__init__` i metoda instancji

Klasa definiuje dane i zachowania wspólne dla pewnego rodzaju obiektów. `__init__` ustawia stan nowej instancji. `self` odnosi się do konkretnego obiektu. Gdy wywołasz `probka.dodaj_powtorzenie()`, Python sam przekaże `probka` jako pierwszy argument metody.

### Przykład A. Metoda zmienia stan próbki

```python
class Probka:
    jednostka = "µl"

    def __init__(self, identyfikator, objetosc):
        self.identyfikator = identyfikator
        self.objetosc = objetosc
        self.powtorzenia = []

    def dodaj_powtorzenie(self, wynik):
        self.powtorzenia.append(wynik)


a = Probka("A1", 50)
b = Probka("B1", 20)
a.dodaj_powtorzenie(0.42)
print(a.powtorzenia, b.powtorzenia)  # [0.42] []
print(a.objetosc, b.objetosc, Probka.jednostka)  # 50 20 µl
```

`objetosc` i `powtorzenia` to atrybuty instancji. `jednostka` to atrybut klasy, dostępny również przez obiekty. Utworzenie listy w `__init__` daje każdej próbce osobną listę.

### Przykład B. Metoda oblicza wynik na podstawie stanu obiektu

```python
class Hodowla:
    def __init__(self, liczba_komorek, objetosc_ml):
        self.liczba_komorek = liczba_komorek
        self.objetosc_ml = objetosc_ml

    def gestosc(self):
        return self.liczba_komorek / self.objetosc_ml


hodowla = Hodowla(600, 3)
print(hodowla.gestosc())  # 200.0
```

## 2. `@property`, setter i enkapsulacja

Właściwość pozwala odczytywać wynik metody tak jak atrybut, np. `probka.objetosc`. Setter może sprawdzić nową wartość przed zapisem. To przykład enkapsulacji. Klasa udostępnia operację przez publiczną nazwę i sama pilnuje poprawności swojego stanu. Nazwa zaczynająca się od jednego podkreślnika wskazuje atrybut wewnętrzny zgodnie z konwencją Pythona.

### Przykład A. Objętość z kontrolą przy zapisie

```python
class Probka:
    def __init__(self, objetosc):
        self.objetosc = objetosc

    @property
    def objetosc(self):
        return self._objetosc

    @objetosc.setter
    def objetosc(self, wartosc):
        if wartosc < 0:
            raise ValueError("Objętość musi być nieujemna.")
        self._objetosc = wartosc


probka = Probka(50)
probka.objetosc = 25
print(probka.objetosc)  # 25
# probka.objetosc = -2  # ValueError, obiekt zachowuje wartość 25
```

Konstruktor i późniejsze przypisanie korzystają z tego samego settera. Setter zapisuje do `self._objetosc`, dzięki czemu nie wywołuje ponownie samego siebie.

### Przykład B. Wynik wyliczany przy odczycie i drugi setter

```python
class Inkubator:
    def __init__(self, temperatura_c):
        self.temperatura_c = temperatura_c

    @property
    def temperatura_c(self):
        return self._temperatura_c

    @temperatura_c.setter
    def temperatura_c(self, wartosc):
        if wartosc < -273.15:
            raise ValueError("Temperatura poniżej zera bezwzględnego.")
        self._temperatura_c = wartosc

    @property
    def temperatura_k(self):
        return self.temperatura_c + 273.15


inkubator = Inkubator(37)
print(f"{inkubator.temperatura_k:.2f}")  # 310.15
inkubator.temperatura_c = 20
print(f"{inkubator.temperatura_k:.2f}")  # 293.15
```

`temperatura_k` jest właściwością tylko do odczytu. Korzysta z aktualnej wartości `temperatura_c` przy każdym odczycie.

## 3. `@classmethod` i `@staticmethod`

| Rodzaj metody | Argument przekazywany przez Pythona | Kiedy użyć |
|---|---|---|
| Metoda instancji | `self`, czyli obiekt | Operacja korzysta ze stanu obiektu lub go zmienia |
| `@classmethod` | `cls`, czyli klasa | Operacja dotyczy klasy, np. tworzy obiekt z innego formatu danych |
| `@staticmethod` | Brak | Operacja jest związana z klasą i korzysta wyłącznie z jawnych argumentów |

### Przykłady A i B. Dwa sposoby utworzenia pomiaru za pomocą metod klasowych

```python
class Odczyt:
    def __init__(self, probka, absorbancja):
        self.probka = probka
        self.absorbancja = absorbancja

    @classmethod
    def z_wiersza(cls, wiersz):
        probka, absorbancja = wiersz.split(";")
        return cls(probka.strip(), float(absorbancja))

    @classmethod
    def zerowy(cls, probka):
        return cls(probka, 0.0)


a = Odczyt.z_wiersza(" A1 ; 0.42 ")
b = Odczyt.zerowy("Kontrola")
print(a.probka, a.absorbancja)  # A1 0.42
print(b.probka, b.absorbancja)  # Kontrola 0.0
```

Obie metody przekazują gotowe argumenty do `cls(...)`, czyli do klasy, na której je wywołano. Konstruktor wciąż obsługuje ustawienie stanu początkowego.

### Przykłady A i B. Konwersja jednostek i sprawdzanie wartości

```python
class Objetosc:
    @staticmethod
    def ml_na_ul(ml):
        return ml * 1000

    @staticmethod
    def czy_dodatnia(wartosc):
        return wartosc > 0


print(Objetosc.ml_na_ul(0.25))  # 250.0
print(Objetosc.czy_dodatnia(0), Objetosc.czy_dodatnia(5))  # False True
```

Obu metod można użyć bez tworzenia instancji. W zadaniu metoda statyczna będzie porządkowała i sprawdzała tekst sekwencji.

## 4. Metody specjalne

Metody specjalne pozwalają używać zwykłych funkcji i operatorów z własnymi obiektami.

| Operacja | Metoda | Co powinna zwrócić |
|---|---|---|
| `str(obj)`, `print(obj)` | `__str__` | Opis czytelny dla użytkownika |
| `repr(obj)` | `__repr__` | Reprezentację przydatną przy debugowaniu |
| `len(obj)` | `__len__` | Nieujemną liczbę całkowitą |
| `a == b` | `__eq__` | Wynik porównania lub `NotImplemented` dla nieobsługiwanego typu |
| `a + b` | `__add__` | Wynik dodawania zgodny z definicją klasy |
| `a - b` | `__sub__` | Wynik odejmowania zgodny z definicją klasy |

### Przykłady A i B. `__str__` i `__repr__` dla dwóch klas

```python
class Probka:
    def __init__(self, kod):
        self.kod = kod

    def __str__(self):
        return f"Próbka {self.kod}"

    def __repr__(self):
        return f"Probka({self.kod!r})"


class Inkubator:
    def __init__(self, temperatura):
        self.temperatura = temperatura

    def __str__(self):
        return f"Inkubator ustawiony na {self.temperatura} °C"

    def __repr__(self):
        return f"Inkubator({self.temperatura!r})"


a = Probka("A1")
b = Inkubator(37)
print(a)        # Próbka A1
print(repr(a))  # Probka('A1')
print(b)        # Inkubator ustawiony na 37 °C
print(repr(b))  # Inkubator(37)
```

`!r` w f-stringu używa reprezentacji wartości, dlatego kod próbki pojawia się w cudzysłowie.

### Przykłady A i B. `__len__` dla tekstu i kolekcji

```python
class Peptyd:
    def __init__(self, reszty):
        self.reszty = reszty

    def __len__(self):
        return len(self.reszty)


class ZestawProbek:
    def __init__(self, probki):
        self.probki = list(probki)

    def __len__(self):
        return len(self.probki)


print(len(Peptyd("MAG")))  # 3
print(len(ZestawProbek(["A1", "B2"])))  # 2
```

W pierwszym przykładzie długość oznacza liczbę reszt aminokwasowych. W drugim oznacza liczbę elementów kolekcji.

### Przykłady A i B. `__eq__` dla różnych definicji równości

```python
class Probka:
    def __init__(self, kod):
        self.kod = kod

    def __eq__(self, other):
        if not isinstance(other, Probka):
            return NotImplemented
        return self.kod == other.kod


class Przedzial:
    def __init__(self, start, koniec):
        self.start = start
        self.koniec = koniec

    def __eq__(self, other):
        if not isinstance(other, Przedzial):
            return NotImplemented
        return (self.start, self.koniec) == (other.start, other.koniec)


a = Probka("A1")
b = Probka("A1")
print(a == b, a is b)  # True False
print(a == "A1")  # False
print(Przedzial(2, 5) == Przedzial(2, 5))  # True
print(Przedzial(2, 5) == Przedzial(2, 6))  # False
```

`==` sprawdza równość zgodnie z regułą klasy. `is` sprawdza tożsamość obiektu. `NotImplemented` informuje Pythona, że ta metoda nie obsługuje danego typu argumentu. Python może wtedy spróbować porównania po stronie drugiego obiektu.

### Przykłady A i B. Operatory `+` i `-`

Zapis `a + b` uruchamia metodę `a.__add__(b)`, a zapis `a - b` metodę `a.__sub__(b)`. Klasa ustala znaczenie obu operacji. Poniżej działania zwracają nowe obiekty. Argument innego typu daje `NotImplemented`. Jeśli Python nie znajdzie obsługiwanej implementacji, wyrażenie zakończy się błędem `TypeError`.

**Przykład A. Dodawanie i odejmowanie liczebności komórek**

```python
class Liczebnosc:
    def __init__(self, komorki):
        if komorki < 0:
            raise ValueError("Liczba komórek musi być nieujemna.")
        self.komorki = komorki

    def __add__(self, other):
        if not isinstance(other, Liczebnosc):
            return NotImplemented
        return Liczebnosc(self.komorki + other.komorki)

    def __sub__(self, other):
        if not isinstance(other, Liczebnosc):
            return NotImplemented
        return Liczebnosc(self.komorki - other.komorki)


a = Liczebnosc(120)
b = Liczebnosc(30)
print((a + b).komorki, (a - b).komorki)  # 150 90
print(a.komorki, b.komorki)  # 120 30
# b - a  # ValueError
```

**Przykład B. Łączenie i odejmowanie zbiorów identyfikatorów próbek**

```python
class ZestawProbek:
    def __init__(self, identyfikatory):
        self.identyfikatory = set(identyfikatory)

    def __add__(self, other):
        if not isinstance(other, ZestawProbek):
            return NotImplemented
        return ZestawProbek(self.identyfikatory | other.identyfikatory)

    def __sub__(self, other):
        if not isinstance(other, ZestawProbek):
            return NotImplemented
        return ZestawProbek(self.identyfikatory - other.identyfikatory)


a = ZestawProbek(["A1", "A2"])
b = ZestawProbek(["A2", "B1"])
print(sorted((a + b).identyfikatory))  # ['A1', 'A2', 'B1']
print(sorted((a - b).identyfikatory))  # ['A1']
```

W pierwszym przykładzie odejmowanie dotyczy liczebności. W drugim `a - b` zostawia identyfikatory obecne w zestawie `a` i usuwa z wyniku te, które są także w zestawie `b`. W zadaniu zdefiniujesz `-` jako skrócenie sekwencji o podaną liczbę znaków od końca.

## 5. Dziedziczenie, `super()` i polimorfizm

Dziedziczenie przydaje się, gdy obiekt klasy pochodnej jest szczególnym przypadkiem obiektu klasy bazowej. Klasa pochodna może odziedziczyć zachowanie, rozszerzyć je za pomocą `super()` albo przesłonić wybraną metodę własną implementacją.

### Przykład A. Rozszerzenie konstruktora i metody

```python
class Probka:
    def __init__(self, kod):
        self.kod = kod

    def opis(self):
        return f"Próbka {self.kod}"


class ProbkaTkanki(Probka):
    def __init__(self, kod, tkanka):
        super().__init__(kod)
        self.tkanka = tkanka

    def opis(self):
        return f"{super().opis()}, tkanka {self.tkanka}"


print(ProbkaTkanki("T1", "mięśniowa").opis())  # Próbka T1, tkanka mięśniowa
```

`super().__init__(kod)` ustawia wspólny atrybut. `super().opis()` pobiera opis bazowy, który klasa pochodna uzupełnia o informację o tkance.

### Przykład B. Dwie implementacje metody użyte w jednej pętli

```python
class ObrazPreparatu:
    def opis(self):
        return "Obraz preparatu"


class ObrazFluorescencyjny(ObrazPreparatu):
    def opis(self):
        return "Obraz fluorescencyjny"


obrazy = [ObrazPreparatu(), ObrazFluorescencyjny()]
for obraz in obrazy:
    print(obraz.opis())

# Obraz preparatu
# Obraz fluorescencyjny
```

To przykład **polimorfizmu**. Pętla wywołuje tę samą metodę na każdym obiekcie, a Python wybiera implementację zgodnie z jego klasą.

### Przykład C. Odziedziczona metoda klasowa i atrybut klasy

```python
class Odczyt:
    JEDNOSTKA = "j.u."

    def __init__(self, wartosc):
        self.wartosc = wartosc

    @classmethod
    def z_tekstu(cls, tekst):
        return cls(float(tekst))

    def opis(self):
        return f"{self.wartosc:g} {self.JEDNOSTKA}"


class OdczytFluorescencji(Odczyt):
    JEDNOSTKA = "RFU"


a = Odczyt.z_tekstu("125")
b = OdczytFluorescencji.z_tekstu("125")
print(a.opis())  # 125 j.u.
print(b.opis())  # 125 RFU
print(type(b).__name__)  # OdczytFluorescencji
```

W obu wywołaniach działa ten sam kod `z_tekstu()`. Dla drugiego wywołania `cls` wskazuje klasę `OdczytFluorescencji`, a odczyt `self.JEDNOSTKA` znajduje wartość zdefiniowaną w tej klasie.

## 6. Kompozycja

Kompozycja pozwala przechowywać obiekty wewnątrz innego obiektu i korzystać z ich metod. Seria stężeń **zawiera** pomiary. W zadaniu w ten sam sposób kolekcja będzie przechowywać analizatory.

```python
class PomiarStezenia:
    def __init__(self, mg_na_l):
        self.mg_na_l = mg_na_l


class SeriaStezen:
    def __init__(self):
        self._pomiary = []

    def dodaj(self, pomiar):
        self._pomiary.append(pomiar)

    def srednia(self):
        return sum(p.mg_na_l for p in self._pomiary) / len(self._pomiary)


seria = SeriaStezen()
seria.dodaj(PomiarStezenia(2.0))
seria.dodaj(PomiarStezenia(6.0))
print(seria.srednia())  # 4.0
```

---

## Zadanie — Analizator DNA i białka (5 pkt)

W pliku `zadanie_01.py` utwórz trzy klasy: `AnalizatorDNA`, `AnalizatorBialka(AnalizatorDNA)` i `ZbiorSekwencji`. Każdy etap jest wart **1 pkt**.

### Etap 1 — Tworzenie i sprawdzanie sekwencji (1 pkt)

Ustaw `AnalizatorDNA.ALFABET = "ACGT"`. W przykładach `dna` oznacza obiekt z identyfikatorem `"dna_A"` i sekwencją `"ATATACGG"`.

| Co dodać | Przykładowe wywołanie | Wynik lub działanie |
|---|---|---|
| `__init__(self, identyfikator, sekwencja)` | `AnalizatorDNA("dna_A", "atat acgg")` | Zapisuje identyfikator, a sekwencję ustawia przez setter. |
| `normalizuj(tekst, alfabet)` jako `@staticmethod` | `AnalizatorDNA.normalizuj(" ac gt ", "ACGT")` | `"ACGT"`. Usuń białe znaki i zamień litery na wielkie. Pusty wynik lub znak spoza alfabetu → `ValueError`. |
| `sekwencja` jako `@property` z setterem | `dna.sekwencja` | `"ATATACGG"`. Setter zapisuje wynik do `_sekwencja` po wywołaniu `normalizuj(tekst, self.ALFABET)`. |
| `z_tekstu(cls, tekst)` jako `@classmethod` | `AnalizatorDNA.z_tekstu("dna_A;atatacgg")` | Dzieli napis przy średniku, usuwa spacje z brzegów pól i zwraca `cls(identyfikator, sekwencja)`. Brak dwóch pól lub pusty identyfikator → `ValueError`. |

### Etap 2 — Długość, opis i porównanie (1 pkt)

| Co dodać | Przykładowe wywołanie | Wynik |
|---|---|---|
| `__len__` | `len(dna)` | `8` |
| `__str__` | `str(dna)` | `"dna_A (8)"` |
| `__repr__` | `repr(dna)` | `"AnalizatorDNA('dna_A', 'ATATACGG')"`. Użyj rzeczywistej nazwy klasy obiektu. |
| `__eq__` | `dna == AnalizatorDNA("kopia", "atatacgg")` | `True`. Porównaj znormalizowane sekwencje obiektów tej samej klasy. Identyfikatory mogą być różne. |
| Sprawdzenie nierówności | `dna == AnalizatorDNA("dna_A", "AT")` | `False`, bo sekwencje się różnią. |

Porównanie analizatorów różnych klas daje `False`. Dla argumentu spoza tej hierarchii `__eq__` zwraca `NotImplemented`.

### Etap 3 — Łączenie, skracanie i skład (1 pkt)

Przyjmij `ogon = AnalizatorDNA("ogon", "TT")`.

| Co dodać | Przykładowe wywołanie | Wynik |
|---|---|---|
| `__add__` | `dna + ogon` | Nowy obiekt `AnalizatorDNA('dna_A+ogon', 'ATATACGGTT')`. |
| `__sub__` | `dna - 2` | Nowy obiekt `AnalizatorDNA('dna_A', 'ATATAC')`. Usuń dwa znaki od końca. |
| `sklad(self)` | `dna.sklad()` | `{'A': 3, 'C': 1, 'G': 2, 'T': 2}`. Policz znaki z `self.ALFABET`, uwzględniając też zera. |

- Oba operatory tworzą nowy obiekt przez `type(self)(identyfikator, sekwencja)`. `dna - 0` daje nowy obiekt z pełną sekwencją.
- `+` przyjmuje analizator tej samej klasy, a `-` liczbę całkowitą z wyłączeniem `bool`. Inny typ → `NotImplemented`. Liczba ujemna lub skrócenie do pustej sekwencji → `ValueError`.

### Etap 4 — Dziedziczenie i proste procenty (1 pkt)

Utwórz `AnalizatorBialka(AnalizatorDNA)` i ustaw w nim `ALFABET = "ACDEFGHIKLMNPQRSTVWY"`.

| Gdzie i co dodać | Przykładowe wywołanie | Wynik |
|---|---|---|
| DNA — `gc_procent` jako `@property` | `dna.gc_procent` | `37.5`. Dodaj liczbę G i C, podziel przez długość, pomnóż przez 100. |
| Białko — odziedziczone `z_tekstu()` | `AnalizatorBialka.z_tekstu("bialko_A;MAFYWA")` | Obiekt `AnalizatorBialka('bialko_A', 'MAFYWA')`. |
| Białko — `procent_fwy(self)` | `bialko.procent_fwy()` | `50.0`. Dodaj liczbę F, W i Y, podziel przez długość, pomnóż przez 100. |
| Białko — przesłonięte `gc_procent` | `bialko.gc_procent` | `TypeError` z komunikatem, że procent GC dotyczy DNA. |

Korzystaj z `sklad()` do obliczania obu procentów. Sprawdź, czy `bialko - 2` daje `AnalizatorBialka('bialko_A', 'MAFY')`.

### Etap 5 — Kolekcja i demonstracja (1 pkt)

| Co dodać do `ZbiorSekwencji` | Przykładowe wywołanie | Wynik lub działanie |
|---|---|---|
| `__init__(self)` | `zbior = ZbiorSekwencji()` | Tworzy pustą listę `_analizatory` dla tego obiektu. |
| `dodaj(self, analizator)` | `zbior.dodaj(dna)`, potem `zbior.dodaj(bialko)` | Zapisuje oba obiekty w kolejności dodania. |
| `__len__(self)` | `len(zbior)` | `2` |
| `raport(self)` | `zbior.raport()` | Łączy wyniki `str(analizator)` znakami nowej linii. Pusta kolekcja → `""`. |
