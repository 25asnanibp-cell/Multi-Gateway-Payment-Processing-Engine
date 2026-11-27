# Assignment 5: Decorator to print the output in a given format

from functools import wraps


def output_decorator(title):
    def decorator(func):
        @wraps(func)
        def wrapper(a, b):
            result = func(a, b)
            print("#" * 26)
            print(f"# {title}")
            print(f"# input: {a}, {b}")
            print(f"# output: {result}")
            print("#" * 26)
            return result
        return wrapper
    return decorator


@output_decorator("Adding")
def add(a, b):
    return a + b


if __name__ == "__main__":
    add(4, 3)
