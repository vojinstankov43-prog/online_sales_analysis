from product import Product
from product_manager import ProductManager

def main():
    # 1. Kreiranje instance ProductManager-a
    manager = ProductManager()

    print("--- Pokretanje sistema i punjenje inventara ---")
    # 2. Kreiranje i dodavanje nekoliko proizvoljnih proizvoda
    p1 = Product("Laptop Lenovo", 85000.00, 5)
    p2 = Product("Miš Logitech", 3500.00, 15)
    p3 = Product("Monitor Dell 24'", 22000.00, 8)
    p4 = Product("Tastatura Mehanička", 7200.00, 10)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    # 3. Prikaz svih proizvoda i ukupne vrednosti inventara
    manager.display_all_products()
    manager.display_total_value()
# Testiranje uklanjanja proizvoda
    manager.remove_product_by_name("Miš Logitech")
    manager.display_all_products()
    manager.display_total_value()
if __name__ == "__main__":
    main()
    