import one  
print("top-level code in two.py")
one.func()
print("Value of __name__ is:", __name__)
if __name__ == "__main__":
    print("two.py is being run directly")
else:
    print("two.py has been imported")
# --- IGNORE ---