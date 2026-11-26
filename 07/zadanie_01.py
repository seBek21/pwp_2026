# Ćwiczenie 07 — Analizator DNA i białka (5 pkt)
#
# Zaimplementuj klasy opisane w cwiczenie_07_klasy.md.
# Każdy etap jest wart 1 pkt.
#
# 1. AnalizatorDNA — tworzenie i walidacja
#    ALFABET = "ACGT". Konstruktor ustawia sekwencję przez setter.
#    normalizuj(tekst, alfabet) to metoda statyczna: usuwa białe znaki,
#    zamienia litery na wielkie i sprawdza alfabet. Setter używa
#    self.ALFABET. Pusta sekwencja lub niedozwolony znak → ValueError.
#    z_tekstu(tekst) to metoda klasowa: rozdziela "id;sekwencja"
#    i zwraca cls(identyfikator, sekwencja).
#
# 2. Długość, opis i porównanie
#    len(dna) → 8; str(dna) → "dna_A (8)".
#    repr(dna) → "AnalizatorDNA('dna_A', 'ATATACGG')".
#    dna == AnalizatorDNA("kopia", "atatacgg") → True.
#    Porównaj sekwencje obiektów tej samej klasy, pomijając identyfikatory.
#
# 3. Łączenie, skracanie i skład
#    dna + AnalizatorDNA("ogon", "TT") → nowy obiekt dna_A+ogon z ATATACGGTT.
#    dna - 2 → nowy obiekt dna_A z ATATAC. dna - 0 → kopia dna.
#    Operatory zachowują typ obiektu i nie zmieniają operandów.
#    Zły typ → NotImplemented. Ujemne skrócenie lub pusty wynik → ValueError.
#    dna.sklad() → {'A': 3, 'C': 1, 'G': 2, 'T': 2}.
#    Uwzględnij wszystkie znaki z alfabetu, także z liczebnością 0.
#
# 4. AnalizatorBialka(AnalizatorDNA) — dziedziczenie
#    dna.gc_procent → 37.5. Właściwość korzysta ze składu sekwencji.
#    W podklasie ustaw ALFABET = "ACDEFGHIKLMNPQRSTVWY".
#    bialko.procent_fwy() → 50.0. Policz udział F, W i Y.
#    bialko.gc_procent → TypeError. Przesłoń tę właściwość.
#
# 5. ZbiorSekwencji — kolekcja i demonstracja
#    dodaj(analizator) → zapisuje obiekt.
#    len(zbior) → liczba obiektów.
#    raport() → łączy wyniki str() dla kolejnych obiektów.
#    W bloku if __name__ == "__main__": wczytaj oba rekordy metodą
#    z_tekstu() i pokaż porównanie, +, -, skład, oba procenty oraz raport.
#
#    Oczekiwany raport:
#    dna_A (8)
#    bialko_A (6)

DANE_DNA = "dna_A;atatacgg"
DANE_BIALKA = "bialko_A;MAFYWA"

# Tutaj zdefiniuj klasy i dodaj część demonstracyjną.
