from collections.abc import Callable


def repeat(times: int):
    def wrapper(func:Callable):
        def inner(*args, **kwargs):
            for i in range(times):
                func(*args, **kwargs)
        return inner
    print("r")
    return wrapper


def beep():
    print("Beep!")

r = repeat(3)
print(r)
beep = r(beep)

beep()