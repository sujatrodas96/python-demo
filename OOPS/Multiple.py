class firstobject(object):
    def __init__ (self):
        super(firstobject, self).__init__()
        print("firstobject constructor called")

class secondobject(object):
    def __init__ (self):
        super(secondobject, self).__init__()
        print("SecondObject constructor called")

class thirdobject(secondobject, firstobject):
    def __init__ (self):
        super(thirdobject, self).__init__()
        print("thirdobject constructor called")
        
# ---------------- MAIN ----------------
obj = thirdobject()
