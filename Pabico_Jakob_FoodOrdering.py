from abc import ABC, abstractmethod

MENU: dict[int, tuple[str, float]] = {
    1: ("Chicken Burger", 120.0),
    2: ("Pepperoni Pizza", 250.0),
    3: ("Carbonara", 180.0),
}


class Payment(ABC):
    def __init__(
        self,
        customer_name: str,
        food_item: str,
        quantity: int,
        unit_price: float,
    ) -> None:
        self.__customer_name: str = customer_name
        self.__food_item: str = food_item
        self.__quantity: int = quantity
        self.__unit_price: float = unit_price

    def get_customer_name(self) -> str:
        return self.__customer_name

    def get_food_item(self) -> str:
        return self.__food_item

    def get_quantity(self) -> int:
        return self.__quantity

    def get_unit_price(self) -> float:
        return self.__unit_price

    def get_total_amount(self) -> float:
        return float(self.__quantity) * self.__unit_price

    @abstractmethod
    def process_payment(self) -> None: ...

    def display_order(self, payment_method: str, payment_details: str) -> None:
        print()
        print(f"Customer: {self.get_customer_name()}")
        print(f"Food Item: {self.get_food_item()}")
        print(f"Quantity: {self.get_quantity()}")
        print(f"Unit Price: PHP {self.get_unit_price():.2f}")
        print(f"Total Amount: PHP {self.get_total_amount():.2f}")
        print(f"Payment Method: {payment_method}")
        print(f"Payment Details: {payment_details}")


class CashPayment(Payment):
    def __init__(
        self,
        customer_name: str,
        food_item: str,
        quantity: int,
        unit_price: float,
        cash_received: float,
    ) -> None:
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.cash_received: float = cash_received

    def process_payment(self) -> None:
        change: float = self.cash_received - self.get_total_amount()
        payment_details: str = (
            f"Cash Received: PHP {self.cash_received:.2f} | Change: PHP {change:.2f}"
        )
        self.display_order("Cash", payment_details)
        print("Payment successful!")


class GCashPayment(Payment):
    def __init__(
        self,
        customer_name: str,
        food_item: str,
        quantity: int,
        unit_price: float,
        reference_number: str,
    ) -> None:
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.reference_number: str = reference_number

    def process_payment(self) -> None:
        payment_details: str = f"GCash Reference Number: {self.reference_number}"
        self.display_order("GCash", payment_details)
        print("Payment successful!")


class CardPayment(Payment):
    def __init__(
        self,
        customer_name: str,
        food_item: str,
        quantity: int,
        unit_price: float,
        card_type: str,
    ) -> None:
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.card_type: str = card_type

    def process_payment(self) -> None:
        payment_details: str = f"Card Type: {self.card_type}"
        self.display_order("Card", payment_details)
        print("Payment successful!")


print("========================================")
print("   FOOD ORDERING AND PAYMENT SYSTEM")
print("========================================")
print()
print("========== FOOD MENU ==========")
for number, item in MENU.items():
    print(f"{number}. {item[0]} - PHP {item[1]:.0f}")
print("===============================")

print()
print("--- CASH ORDER ---")
cash_name: str = input("Enter customer name: ").strip()
while True:
    cash_selection_input: str = input("Select food item (1-3): ").strip()
    try:
        cash_selection: int = int(cash_selection_input)
    except ValueError:
        print("Invalid selection. Please enter 1, 2, or 3.")
        continue
    if cash_selection in MENU:
        break
    print("Invalid selection. Please enter 1, 2, or 3.")
while True:
    cash_quantity_input: str = input("Enter quantity: ").strip()
    try:
        cash_quantity: int = int(cash_quantity_input)
    except ValueError:
        print("Quantity must be a whole number.")
        continue
    if cash_quantity >= 1:
        break
    print("Quantity must be at least 1.")
cash_food_item: str = MENU[cash_selection][0]
cash_unit_price: float = MENU[cash_selection][1]
cash_total: float = float(cash_quantity) * cash_unit_price
print(f"Total Amount: PHP {cash_total:.2f}")
while True:
    cash_received_input: str = input("Enter cash received: ").strip()
    try:
        cash_received: float = float(cash_received_input)
    except ValueError:
        print("Cash received must be a valid amount.")
        continue
    if cash_received >= cash_total:
        break
    print(f"Cash received must be at least PHP {cash_total:.2f}.")

print()
print("--- GCASH ORDER ---")
gcash_name: str = input("Enter customer name: ").strip()
while True:
    gcash_selection_input: str = input("Select food item (1-3): ").strip()
    try:
        gcash_selection: int = int(gcash_selection_input)
    except ValueError:
        print("Invalid selection. Please enter 1, 2, or 3.")
        continue
    if gcash_selection in MENU:
        break
    print("Invalid selection. Please enter 1, 2, or 3.")
while True:
    gcash_quantity_input: str = input("Enter quantity: ").strip()
    try:
        gcash_quantity: int = int(gcash_quantity_input)
    except ValueError:
        print("Quantity must be a whole number.")
        continue
    if gcash_quantity >= 1:
        break
    print("Quantity must be at least 1.")
gcash_food_item: str = MENU[gcash_selection][0]
gcash_unit_price: float = MENU[gcash_selection][1]
gcash_total: float = float(gcash_quantity) * gcash_unit_price
print(f"Total Amount: PHP {gcash_total:.2f}")
reference_number: str = input("Enter GCash reference number: ").strip()

print()
print("--- CARD ORDER ---")
card_name: str = input("Enter customer name: ").strip()
while True:
    card_selection_input: str = input("Select food item (1-3): ").strip()
    try:
        card_selection: int = int(card_selection_input)
    except ValueError:
        print("Invalid selection. Please enter 1, 2, or 3.")
        continue
    if card_selection in MENU:
        break
    print("Invalid selection. Please enter 1, 2, or 3.")
while True:
    card_quantity_input: str = input("Enter quantity: ").strip()
    try:
        card_quantity: int = int(card_quantity_input)
    except ValueError:
        print("Quantity must be a whole number.")
        continue
    if card_quantity >= 1:
        break
    print("Quantity must be at least 1.")
card_food_item: str = MENU[card_selection][0]
card_unit_price: float = MENU[card_selection][1]
card_total: float = float(card_quantity) * card_unit_price
print(f"Total Amount: PHP {card_total:.2f}")
card_type: str = input("Enter card type (Visa/Mastercard): ").strip()

orders: list[Payment] = [
    CashPayment(
        cash_name, cash_food_item, cash_quantity, cash_unit_price, cash_received
    ),
    GCashPayment(
        gcash_name, gcash_food_item, gcash_quantity, gcash_unit_price, reference_number
    ),
    CardPayment(card_name, card_food_item, card_quantity, card_unit_price, card_type),
]

print()
print("========================================")
print("       ORDER SUMMARY")
print("========================================")
for order in orders:
    order.process_payment()
    print()
    print("----------------------------------------")
print()
print("========================================")
print("      END OF PROGRAM")
print("========================================")
