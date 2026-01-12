# lab(decorations)1

def deco(fun):
    def wrapper():
        print("Before the function runs")
        function()
        print("After the function runs")
    return wrapper
def fun():
    print("Say_Hello")
fun()
