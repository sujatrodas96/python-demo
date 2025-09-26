class base1 :
    def fun(self):
        print("base1 class function")

class base2(base1):
   def fun1(self):
       print("base2 class function")

ob=base2()
ob.fun()  # it will call the base1 class function because of inheritance
ob.fun1()  # it will call the base2 class function