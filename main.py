from product import Product
from product_manager import ProductManager

def main():
    # 1. Kreiranje instance ProductManager-a
    manager = ProductManager()

    print("--- Pokretanje sistema i punjenje inventara ---")
    # ZADATAK FAZA 7: Menjamo imena proizvoda i njihove količine
    p1 = Product("Laptop Lenovo Pro", 85000.00, 3) # Promenjeno ime i količina
    p2 = Product("Miš Logitech Wireless", 3500.00, 20) # Promenjeno ime i količina
    p3 = Product("Monitor Dell 24' IPS", 22000.00, 5) # Promenjeno ime i količina
    p4 = Product("Tastatura Mehanička RGB", 7200.00, 12) # Promenjeno ime i količina

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    # ZADATAK FAZA 7: Obrisane su linije koda za prikaz proizvoda i ukupnu vrednost inventara!
    print("\n[INFO] Prikaz celog inventara je namerno uklonjen na main grani.")

if __name__ == "__main__":
    main()
    