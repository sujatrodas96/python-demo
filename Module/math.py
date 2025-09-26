import math

a = 10
b = 20

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    return x / y
def mod(x, y):
    return x % y
def power(x, y):
    return math.pow(x, y)
def floor_div(x, y):
    return x // y
def sqrt(x):
    return math.sqrt(x)
def factorial(x):
    return math.factorial(x)
def log(x, base):
    return math.log(x, base)
def sin(x):
    return math.sin(x)
def cos(x):
    return math.cos(x)
def tan(x):
    return math.tan(x)
def degrees(x):
    return math.degrees(x)
def radians(x):
    return math.radians(x)
def ceil(x):
    return math.ceil(x)
def floor(x):
    return math.floor(x)
def gcd(x, y):
    return math.gcd(x, y)
def lcm(x, y):
    return abs(x * y) // math.gcd(x, y)
def exp(x):
    return math.exp(x)
def sinh(x):
    return math.sinh(x)
def cosh(x):
    return math.cosh(x)
def tanh(x):
    return math.tanh(x)
def asinh(x):
    return math.asinh(x)
def acosh(x):
    return math.acosh(x)
def atanh(x):
    return math.atanh(x)
def hypot(x, y):
    return math.hypot(x, y)
def is_prime(x):
    if x <= 1:
        return False
    for i in range(2, int(math.sqrt(x)) + 1):
        if x % i == 0:
            return False
    return True
def prime_factors(x):
    factors = []
    for i in range(2, x + 1):
        while x % i == 0:
            factors.append(i)
            x //= i
    return factors
def fibonacci(n):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_fib)
    return fib_sequence[:n]

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)
def fibonacci_recursive(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = fibonacci_recursive(n - 1)
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
        return fib_sequence
def gcd_recursive(x, y):
    if y == 0:
        return x
    else:
        return gcd_recursive(y, x % y)
    

def lcm_recursive(x, y):
    return abs(x * y) // gcd_recursive(x, y)
def is_prime_recursive(x, i=2):
    if x <= 1:
        return False
    if i * i > x:
        return True
    if x % i == 0:
        return False
    return is_prime_recursive(x, i + 1)
def prime_factors_recursive(x, i=2, factors=None):
    if factors is None:
        factors = []
    if x < 2:
        return factors
    if x % i == 0:
        factors.append(i)
        return prime_factors_recursive(x // i, i, factors)
    else:
        return prime_factors_recursive(x, i + 1, factors)
    



    # Additional functions can be added here as needed.


obj = math.pi  # Example object from math module
print("Value of pi:", obj)
print("Addition:", add(a, b))
print("Subtraction:", sub(b, a))
print("Multiplication:", mul(a, b))
print("Division:", div(b, a))
print("Modulus:", mod(b, a))
print("Power:", power(a, b))
print("Floor Division:", floor_div(b, a))   
print("Square Root:", sqrt(a))
print("Factorial:", factorial(a))
print("Logarithm (base 10):", log(a, 10))
print("Sine (in radians):", sin(a))
print("Cosine (in radians):", cos(a))
print("Tangent (in radians):", tan(a))
print("Degrees:", degrees(a))
print("Radians:", radians(a))
print("Ceiling:", ceil(a))
print("Floor:", floor(a))
print("GCD:", gcd(a, b))
print("LCM:", lcm(a, b))
print("Exponential:", exp(a))
print("Hyperbolic Sine:", sinh(a))
print("Hyperbolic Cosine:", cosh(a))
print("Hyperbolic Tangent:", tanh(a))
print("Inverse Hyperbolic Sine:", asinh(a))
print("Inverse Hyperbolic Cosine:", acosh(a))
print("Inverse Hyperbolic Tangent:", atanh(0.5))  # Input
print("Hypotenuse:", hypot(a, b))
print("Is Prime:", is_prime(a))
print("Prime Factors:", prime_factors(a))
print("Fibonacci Sequence:", fibonacci(10))  # First 10 Fibonacci numbers
print("Factorial (recursive):", factorial_recursive(a))
print("Fibonacci (recursive):", fibonacci_recursive(10))  # First 10 Fibonacci
print("GCD (recursive):", gcd_recursive(a, b))
print("LCM (recursive):", lcm_recursive(a, b))
print("Is Prime (recursive):", is_prime_recursive(a))
print("Prime Factors (recursive):", prime_factors_recursive(a))