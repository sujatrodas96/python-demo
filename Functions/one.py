def func():
    print("Function in one.py")

print("top-level code in one.py")
print("Value of __name__ is:", __name__)
if __name__ == "__main__":
    print("one.py is being run directly")
else:
    print("one.py has been imported")