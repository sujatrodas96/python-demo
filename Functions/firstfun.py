def add(a, b):
    return a + b

# Example usage
print(add(5, 3))
print(add(10, 20))

def subtract(a, b):
    return a - b

# Example usage
print(subtract(10, 5))

def multiply(a, b):
    return a * b

# Example usage
print(multiply(5, 3))
print(multiply(10, 20))

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Division by zero error"

# Example usage
print(divide(10, 2))
print(divide(10, 1))

def power(a, b):
    return a ** b

# Example usage
print(power(2, 3))
print(power(5, 2))