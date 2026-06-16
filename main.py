import random
from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    # 1. Kreiranje instance ProductManager-a
    manager = ProductManager()

    print("--- Pokretanje sistema i punjenje inventara ---")
    # Zadržavamo ažurirane proizvode i količine sa main grane (iz Koraka 7.2)
    p1 = Product("Laptop Lenovo Pro", 85000.00, 3)
    p2 = Product("Miš Logitech Wireless", 3500.00, 20)
    p3 = Product("Monitor Dell 24' IPS", 22000.00, 5)
    p4 = Product("Tastatura Mehanička RGB", 7200.00, 12)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    # Prethodno dodata funkcionalnost uklanjanja (Faza 4/5)
    manager.remove_product_by_name("Miš Logitech Wireless")

    # 3. Kreiranje instance klase Cart (Faza 6) - Zadržavamo funkcionalnost korpe
    customer_cart = Cart()

    # Biramo 3 slučajna proizvoda iz preostalih dostupnih proizvoda u menadžeru
    if len(manager.products) >= 3:
        random_products = random.sample(manager.products, 3)
        print("\n--- Automatsko dodavanje 3 nasumična proizvoda u korpu ---")
        for prod in random_products:
            customer_cart.add_to_cart(prod, 1)
    else:
        print("\nNema dovoljno jedinstvenih proizvoda u inventaru za nasumičan odabir.")

    # 4. Ispis sadržaja korpe i ukupnog iznosa za naplatu
    customer_cart.display_cart()

if __name__ == "__main__":
    main()
    