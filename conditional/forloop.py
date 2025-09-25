Fruits = ["Apple", "Banana", "Mango", 1, 2, 3.5, 4.5]
for fruit in Fruits:
    print("Fruit is:", fruit)

print("---------------new line------\n----new line---------------")
for i in range(1, 11):
        if i == 5:
            continue
        print("i is:", i)

print("Loop has ended")

print("---------------new line------\n----new line---------------")
for i in range(1, 11):
        if i == 5:
            break
        print("i is:", i)