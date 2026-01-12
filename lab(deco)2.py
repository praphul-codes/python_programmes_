# lab(decorator)2

def positive_numbers(fun):
    def wrapper(n):
        if n<=0:
            print("Error:only positive numbers allowed")
        else:
            print("positive_numbers")
    return w
def show(n):
    print("Number:",n)
show(5)
show(-3)
