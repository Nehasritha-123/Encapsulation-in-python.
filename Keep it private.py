class myclass:
    _privateVar = 27
def _PrivMeth(self):
    print("I am inside the class")
def hello(self):
    print("privateVar value:" , myclass._privateVar)
foo = myclass()
foo ._PrivMeth()
foo .hello()



    
