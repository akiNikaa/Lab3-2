# Wyjaśnienie demonstracji przypisania i kopii listy:
# `oryginal` i `alias` wskazują na ten sam obiekt listy w pamięci (`oryginal is alias` -> True).
# Dlatego `alias.append("Lalka")` modyfikuje również listę `oryginal`.
# `kopia` to osobny obiekt listy utworzony przez `.copy()` (`oryginal is kopia` -> False).
# Wartości `oryginal` i `kopia` nie są równe (`oryginal == kopia` -> False), ponieważ `oryginal`
# (oraz `alias`) zawiera teraz trzy elementy ["Solaris", "Diuna", "Lalka"], a `kopia`
# nadal dwa elementy ["Solaris", "Diuna"].

zasoby = [
    {"tytul": "Solaris", "rok": 1961, "tagi": {"SF", "klasyka"}},
    {"tytul": "Diuna", "rok": 1965, "tagi": {"SF", "przygoda"}},
    {"tytul": "Lalka", "rok": 1890, "tagi": {"klasyka", "obyczajowa"}},
    {"tytul": "Wiedźmin: Ostatnie życzenie", "rok": 1993, "tagi": {"fantasy", "przygoda"}},
    {"tytul": "Rok 1984", "rok": 1949, "tagi": {"SF", "klasyka"}},
    {"tytul": "Folwark zwierzęcy", "rok": 1945, "tagi": {"klasyka", "satyra"}},
]

def format_zasob(zasob: dict) -> str:
    tagi_posortowane = ", ".join(sorted(zasob["tagi"]))
    return f"{zasob['tytul']} ({zasob['rok']}) [{tagi_posortowane}]"

def show_catalog(katalog: list[dict]) -> None:
    if not katalog:
        print("Katalog jest pusty.")
        return
    for pozycja in katalog:
        print(format_zasob(pozycja))

def search_by_title(katalog: list[dict], fraza: str) -> list[dict]:
    fraza_lower = fraza.strip().lower()
    return [pozycja for pozycja in katalog if fraza_lower in pozycja["tytul"].lower()]

def search_by_year(katalog: list[dict], rok: int) -> list[dict]:
    return [pozycja for pozycja in katalog if pozycja["rok"] == rok]

def all_tags(katalog: list[dict]) -> set[str]:
    wszystkie: set[str] = set()
    for pozycja in katalog:
        wszystkie |= pozycja["tagi"]
    return wszystkie

def find_by_tag(katalog: list[dict], tag: str) -> list[dict]:
    tag_czysty = tag.strip().lower()
    return [pozycja for pozycja in katalog if any(t.lower() == tag_czysty for t in pozycja["tagi"])]

def common_for_two_tags(katalog: list[dict], tag1: str, tag2: str) -> list[dict]:
    t1 = tag1.strip().lower()
    t2 = tag2.strip().lower()
    return [
        pozycja
        for pozycja in katalog
        if any(t.lower() == t1 for t in pozycja["tagi"])
        and any(t.lower() == t2 for t in pozycja["tagi"])
    ]

def filter_catalog(katalog: list[dict], minimalny_rok: int) -> list[dict]:
    return [pozycja.copy() for pozycja in katalog if pozycja["rok"] >= minimalny_rok]

def demo_kopiowania() -> None:
    oryginal = ["Solaris", "Diuna"]
    alias = oryginal
    kopia = oryginal.copy()

    alias.append("Lalka")
    print(oryginal)
    print(kopia)
    print(oryginal is alias)
    print(oryginal == kopia)

def wczytaj_rok() -> int | None:
    raw = input("Podaj rok: ").strip()
    try:
        return int(raw)
    except ValueError:
        print("Niepoprawny format roku.")
        return None

def main() -> None:
    while True:
        print("\n1. Wyświetl cały katalog")
        print("2. Wyszukaj zasoby po tytule lub roku")
        print("3. Wyświetl wszystkie unikalne tagi")
        print("4. Znajdź zasoby mające wskazany tag")
        print("5. Wyznacz zasoby wspólne dla dwóch tagów")
        print("6. Utwórz nową listę zasobów spełniających warunek (rok >= podany)")
        print("7. Pokaż demonstrację przypisania i kopii listy")
        print("0. Zakończ")

        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            show_catalog(zasoby)
        elif wybor == "2":
            tryb = input("Szukać po (t)ytule czy (r)oku? ").strip().lower()
            if tryb == "t":
                fraza = input("Podaj fragment tytułu: ")
                wyniki = search_by_title(zasoby, fraza)
                show_catalog(wyniki)
            elif tryb == "r":
                rok = wczytaj_rok()
                if rok is not None:
                    wyniki = search_by_year(zasoby, rok)
                    show_catalog(wyniki)
            else:
                print("Niepoprawny wybór.")
        elif wybor == "3":
            tagi = sorted(all_tags(zasoby), key=str.lower)
            print(", ".join(tagi))
        elif wybor == "4":
            tag = input("Podaj tag: ")
            wyniki = find_by_tag(zasoby, tag)
            show_catalog(wyniki)
        elif wybor == "5":
            tag1 = input("Podaj pierwszy tag: ")
            tag2 = input("Podaj drugi tag: ")
            wyniki = common_for_two_tags(zasoby, tag1, tag2)
            show_catalog(wyniki)
        elif wybor == "6":
            rok = wczytaj_rok()
            if rok is not None:
                nowa_lista = filter_catalog(zasoby, rok)
                show_catalog(nowa_lista)
                print(f"Liczba elementów w oryginale: {len(zasoby)}, w nowej liście: {len(nowa_lista)}")
        elif wybor == "7":
            demo_kopiowania()
        elif wybor == "0":
            break
        else:
            print("Niepoprawny wybór.")
  
if __name__ == "__main__":
    main()