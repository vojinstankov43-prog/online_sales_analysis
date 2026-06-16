from product import Product

class Cart:
    def __init__(self):
        """
        Inicijalizacija korpe sa praznom listom stavki (proizvoda).
        """
        self.cart_items = []

    def add_to_cart(self, product: Product, quantity_to_add: int):
        """
        Dodaje proizvod u korpu ako ga ima dovoljno na stanju.
        """
        if product.quantity >= quantity_to_add:
            # Pravimo privremenu instancu proizvoda za korpu sa izabranom količinom
            item_in_cart = Product(product.name, product.price, quantity_to_add)
            self.cart_items.append(item_in_cart)
            # Smanjujemo stanje u glavnom inventaru prodavnice
            product.update_quantity(-quantity_to_add)
            print(f"[KORPA] Dodato: {quantity_to_add}x {product.name}")
        else:
            print(f"[UPOZORENJE] Nema dovoljno proizvoda '{product.name}' na stanju. Dozvoljeno: {product.quantity}")

    def calculate_total_price(self) -> float:
        """
        Računa ukupnu vrednost svih proizvoda u korpi.
        """
        return sum(item.price * item.quantity for item in self.cart_items)

    def display_cart(self):
        """
        Prikazuje trenutni sadržaj korpe i ukupan iznos za naplatu.
        """
        if not self.cart_items:
            print("\nVaša korpa je prazna.")
            return

        print("\n=== SADRŽAJ KORPE ZA KUPCOVU NAPLATU ===")
        for item in self.cart_items:
            print(f"- {item.name} | Količina: {item.quantity} | Ukupno: {item.price * item.quantity:.2f} RSD")
        print("----------------------------------------")
        print(f"UKUPNO ZA NAPLATU: {self.calculate_total_price():.2f} RSD")
        print("========================================")
        