from product import Product

class ProductManager:
    def __init__(self):
        """
        Inicijalizacija menadžera proizvoda sa praznom listom dostupnih proizvoda.
        """
        self.products = []

    def add_product(self, product: Product):
        """
        Dodaje novi proizvod u listu dostupnih proizvoda.
        """
        self.products.append(product)
        print(f"Uspješno dodat proizvod u inventar: {product.name}")

    def display_all_products(self):
        """
        Prikazuje sve proizvode koji se trenutno nalaze u inventaru.
        """
        if not self.products:
            print("Inventar je trenutno prazan.")
            return
        
        print("\n--- TRENUTNI INVENTAR PROIZVODA ---")
        for product in self.products:
            product.display_info()
        print("-----------------------------------")

    def total_inventory_value(self) -> float:
        """
        Izračunava i vraća ukupnu vrijednost svih proizvoda na stanju (cena * količina).
        """
        total_value = sum(product.price * product.quantity for product in self.products)
        return total_value

    def display_total_value(self):
        """
        Ispisuje ukupnu vrijednost inventara.
        """
        value = self.total_inventory_value()
        print(f"Ukupna vrednost celog inventara: {value:.2f} RSD")
        