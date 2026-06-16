import random
from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    # 1. Kreiranje instance ProductManager-a
    manager = ProductManager()

    print("--- Pokretanje sistema i punjenje inventara ---")
    # 2. Kreiranje i dodavanje proizvoda
    p1 = Product("Laptop Lenovo", 85000.00, 5)
    p2 = Product("Miš Logitech", 3500.00, 15)
    p3 = Product("Monitor Dell 24'", 22000.00, 8)
    p4 = Product("Tastatura Mehanička", 7200.00, 10)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    # Prikaz početnog inventara
    manager.display_all_products()
    manager.display_total_value()

    # Prethodno dodata funkcionalnost uklanjanja (Faza 4/5)
    manager.remove_product_by_name("Miš Logitech")

    # 3. Kreiranje instance klase Cart (Faza 6)
    customer_cart = Cart()

    # Biramo 3 slučajna proizvoda iz preostalih dostupnih proizvoda u menadžeru
    if len(manager.products) >= 3:
        random_products = random.sample(manager.products, 3)
        print("\n--- Automatsko dodavanje 3 nasumična proizvoda u korpu ---")
        for prod in random_products:
            # Dodajemo po 1 komad od svakog izabranog proizvoda u korpu
            customer_cart.add_to_cart(prod, 1)
    else:
        print("\nNema dovoljno jedinstvenih proizvoda u inventaru za nasumičan odabir.")

    # 4. Ispis sadržaja korpe i ukupnog iznosa za naplatu
    customer_cart.display_cart()

if __name__ == "__main__":
    main()
    