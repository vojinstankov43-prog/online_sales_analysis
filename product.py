class Product:
    def __init__(self, name: str, price: float, quantity: int):
        """
        Inicijalizacija proizvoda sa nazivom, cenom i količinom.
        """
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """
        Prikazuje osnovne informacije o proizvodu.
        """
        print(self.get_info_string())

    def get_info_string(self) -> str:
        """
        Pomoćna metoda koja vraća formatiran string sa informacijama o proizvodu.
        Ovo koristimo radi lakšeg kasnijeg prikaza u korpi i menadžeru.
        """
        return f"Proizvod: {self.name} | Cena: {self.price:.2f} RSD | Količina na stanju: {self.quantity}"

    def update_quantity(self, amount: int):
        """
        Ažurira količinu proizvoda na stanju. 
        Amount može biti pozitivan (dodavanje na stanje) ili negativan (smanjivanje stanja).
        """
        self.quantity += amount
        if self.quantity < 0:
            self.quantity = 0  # Količina ne može pasti ispod nule
            