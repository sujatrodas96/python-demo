import random

print(random.randint(1, 10))
print(random.choice(['apple', 'banana', 'cherry']))
print(random.random())
print(random.sample(range(100), 5))
print(random.shuffle([1, 2, 3, 4, 5]))
print(random.uniform(1.5, 10.5))
print(random.seed(42))
print(random.getrandbits(8))