def add_and_convert_to_hex(num1, num2):
    """
    Add two integers and convert the result to hexadecimal notation.

    Args:
        num1: First integer
        num2: Second integer

    Returns:
        Hexadecimal string representation of the sum
    """
    result = num1 + num2
    hex_result = hex(result)
    return hex_result


if __name__ == "__main__":
    # Example usage
    try:
        num1 = int(input("Enter first integer: "))
        num2 = int(input("Enter second integer: "))

        hex_value = add_and_convert_to_hex(num1, num2)

        print(f"\n{num1} + {num2} = {num1 + num2}")
        print(f"Hexadecimal: {hex_value}")
        print(f"Hexadecimal (uppercase): {hex_value.upper()}")

    except ValueError:
        print("Error: Please enter valid integers.")


# testing /push skill on claude code
