def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price  # Calculate the discount amount.
        final_price = price - discount_amount # Subtract the discount from the original price.
        return final_price
    else:
        return price # If the discount is less than 20%, return the original price.

# Example usage:
print(calculate_discount(1000, 25))  # Should apply discount -> 750.0
print(calculate_discount(1000, 15))  # Should return original price -> 1000
print(calculate_discount(1000, 20))  # Should apply 20% discount → 800.0
