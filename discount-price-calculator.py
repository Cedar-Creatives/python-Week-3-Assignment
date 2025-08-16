def calculate_discount(price, discount_percent):
    """Calculate final price after applying discount if 20% or higher"""
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

# Simple user input and output
price = float(input("Enter the original price: $"))
discount = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount)

print(f"Final price:${final_price}")

