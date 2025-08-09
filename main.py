def binary_to_decimal(binary_str):
    """
    Convert binary string to decimal number
    """
    decimal_number = int(binary_str, 2)  # built-in conversion
    return decimal_number

# Example usage
binary_input = input("Enter a binary number: ")
decimal_output = binary_to_decimal(binary_input)
print(f"Binary {binary_input} in decimal is {decimal_output}")
