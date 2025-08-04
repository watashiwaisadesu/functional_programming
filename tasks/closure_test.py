def outer():
    x = 5
    y=3
    def inner():
        print(f"x = {y}")
    return inner

f = outer()
f()  # x = 5
