def add(a, b, c, d):
    print("the A value is:", a)
    print("the B value is:", b)
    print("the C value is:", c)
    print("the D value is:", d)
    sum=a+b+c+d
    print("The sum is:", sum)

print(add(a=2,b=3,c=4,d=5))
# print(add(1,2,3,4))

def random_function(a, b, c, d):
        sum = a**d + b**c
        return sum

print(random_function(a=2,b=3,c=4,d=5))

def users(user, *users):
    print("The First user is:", user)
    for i in users:
        print("The other users are:", i)

print(users("Sujatro", "Rana", "Anik", "Raju", "Rony"))


def myfunc(arg1, arg2, arg3, *args, **kwargs):
    print("The First argument is:", arg1)
    print("The Second argument is:", arg2)
    print("The Third argument is:", arg3)
    print("The other positional arguments are:", args)
    print("The keyword arguments are:", kwargs)


print(myfunc(1,2,3,4,5,6,name="Sujatro", age=24, city="Kolkata"))
