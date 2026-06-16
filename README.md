# Online Sales Analysis

Ovaj projekat predstavlja funkcionalan Python sistem za analizu prodajnih podataka i upravljanje korpom u online prodavnici, razvijen primenom naprednih koncepata objektno-orijentisanog programiranja (OOP) i Git sistema za kontrolu verzija.

## Struktura projekta i klase

Projekat se sastoji od sledećih komponenti:

* **`product.py` (Klasa `Product`):** Modeluje pojedinačni proizvod. Sadrži atribute za naziv (`name`), cenu (`price`) i količinu na stanju (`quantity`), kao i metode za prikaz informacija i ažuriranje stanja.
* **`product_manager.py` (Klasa `ProductManager`):** Upravlja celokupnim inventarom prodavnice. Omogućava dodavanje novih proizvoda, brisanje proizvoda po imenu, prikaz kompletnog inventara i računanje ukupne vrednosti svih artikala na lageru.
* **`cart.py` (Klasa `Cart`):** Upravlja potrošačkom korpom kupca. Omogućava dodavanje artikala (uz proveru dostupnosti na stanju), prikaz trenutnog sadržaja korpe i obračunavanje konačnog iznosa za naplatu.
* **`main.py`:** Glavni izvršni skript koji inicijalizuje sistem, puni inventar artiklima, simulira uklanjanje proizvoda, vrši nasumičan odabir stavki za korpu i simulira proces naplate.

## Upravljanje verzijama (Git & GitHub)
Tokom razvoja projekta demonstrirane su sledeće prakse:
1.  Rad sa granama (`add-product-removal` i `add-cart-functionality`).
2.  Uspešno ručno rešavanje konflikata u kodu prilikom spajanja grana (*Merge Conflict Resolution*).
3.  Zaštita osetljivih podataka i filtriranje repozitorijuma kroz `.gitignore` (izuzimanje `config.json` fajla i `.png` snimaka ekrana).
