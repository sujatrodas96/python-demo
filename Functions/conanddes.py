class PrivateProtectedPublic:
    def __init__(self):
        self.__private = 10       # Private (name mangling will happen)
        self._protected = 20      # Protected (convention, not enforced)
        self.public = 30          # Public (directly accessible)

    def __myprivate(self):        # Private method
        print("I am a private method")

    def show_all(self):           # Public method to show all values
        print("Private:", self.__private)
        print("Protected:", self._protected)
        print("Public:", self.public)


# ---------------- MAIN ----------------
obj = PrivateProtectedPublic()

# ✅ Access public
print("Public:", obj.public)

# ✅ Access protected (not recommended, but possible)
print("Protected:", obj._protected)

# ❌ Direct private access will fail
# print(obj.__private)  # AttributeError

# ✅ Correct way to access private (via name mangling)
print("Private:", obj._PrivateProtectedPublic__private)

# ✅ Call private method via name mangling
obj._PrivateProtectedPublic__myprivate()

# ✅ Access using a public method inside the class
# obj.show_all()
