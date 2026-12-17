# Q89. Create a decorator that prints a message before calling a function.

from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Calling function")
        return function(*args, **kwargs)
    return wrapper


@announce
def greet(name):
    print("Hello,", name)


if __name__ == "__main__":
    greet("Anita")


# Output:
# Calling function
# Hello, Anita
