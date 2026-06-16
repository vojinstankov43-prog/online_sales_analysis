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
   
    def remove_product_by_name(self, name: str):
        """
        Uklanja proizvod iz inventara na osnovu njegovog imena.
        """
        initial_count = len(self.products)
        # Filtriramo listu tako da zadržimo sve proizvode OSIM onog sa unesenim imenom
        self.products = [product for product in self.products if product.name.lower() != name.lower()]
        
        if len(self.products) < initial_count:
            print(f"\n[BRISANJE] Proizvod '{name}' je uspešno uklonjen iz inventara.")
        else:
            print(f"\n[BRISANJE] Proizvod '{name}' nije pronađen u inventaru.")
            