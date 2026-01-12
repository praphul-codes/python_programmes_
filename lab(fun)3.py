#lab(functions)3

def show_info(**kwargs):
    for key, value in kwargs.items():
        print(key, "=", value)

show_info(name="Praphul", age=20, course="BCA")
