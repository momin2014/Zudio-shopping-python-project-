class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}: Rs.{self.price:.2f}"

class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_product(self, product):
        self.cart.append(product)
        print(f"Added {product.name} to cart.")

    def remove_product(self):
        if not self.cart:
            print("Your cart is empty. Nothing to remove.")
            return

        print("\nYour Shopping Cart:")
        for i, product in enumerate(self.cart, 1):
            print(f"{i}. {product}")

        choice = input("Enter the number of the product to remove (or type 'cancel' to go back): ")

        if choice.lower() == 'cancel':
            return

        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(self.cart):
                removed_product = self.cart.pop(index)
                print(f"Removed {removed_product.name} from your cart.")
            else:
                print("Invalid product number.")
        else:
            print("Invalid input. Please enter a number.")

    def view_cart(self):
        if not self.cart:
            print("Your cart is empty.")
            return
        print("\nYour Shopping Cart:")
        for product in self.cart:
            print(product)
        print(f"Total: Rs.{self.calculate_total():.2f}\n")

    def calculate_total(self):
        return sum(product.price for product in self.cart)

def main():
    products = [
        Product("Lipstick", 149),
        Product("Foundation", 200),
        Product("Mascara", 150),
        Product("Eyeliner", 199),
        Product("Kajal", 99),
        Product("Wet Wipes", 49),
        Product("Nail Polish", 79),
        Product("Perfume", 499),
        Product("Liquid Lipstick", 200),
    ]

    cart = ShoppingCart()

    while True:
        print("\nWEL-COME TO ZUDIO STORE\nAvailable Products:")
        for i, product in enumerate(products, 1):
            print(f"{i}. {product}")

        print("\nOptions: ")
        print("Type the product number to add it to cart.")
        print("Type 'remove' to remove an item from cart.")
        print("Type 'checkout' to proceed to payment.")

        choice = input("Enter your choice: ")

        if choice.lower() == 'checkout':
            break
        elif choice.lower() == 'remove':
            cart.remove_product()
        elif choice.isdigit() and 1 <= int(choice) <= len(products):
            cart.add_product(products[int(choice) - 1])
        else:
            print("Invalid choice, please try again.")

    cart.view_cart()
    print("Thank you for shopping with us!")

if __name__ == "__main__":
    main()


def calculate_discount(amount):
    if amount > 1000:
        discount = amount * 0.10
    else:
        discount = 0
    return discount

# Example usage
amount = float(input("Enter purchase amount: "))
discount = calculate_discount(amount)
final_amount = amount - discount

print(f"Discount: ${discount:.2f}")
print(f"Final amount after discount: ${final_amount:.2f}")

# payment mode
def payment():
    print("How would you like to pay?")
    print("1. Cash")
    print("2. Card")
    print("3. UPI")
    
    choice = input("Enter the number of your choice: ")

    if choice == "1":
        print("You chose to pay with Cash.\nYour payment has been completed, Thank You..! visit again..!.")
    elif choice == "2":
        card_number = input("Enter your card number: ")
        print(f"Processing card payment for card ending in {card_number[-4:]}...\nYour payment has been completed, Thank You..! visit again..!.")
    elif choice == "3":
        upi_id = input("Enter your UPI ID: ")
        print(f"Processing UPI payment for {upi_id}...\nYour payment has been completed,\n Thank You..! visit again..! .")
    else:
        print("Invalid choice. Please try again.")

# Run the payment function
payment()

