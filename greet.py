def greet(name):
    if not name:
        name = "world"
    return f"Hello, {name}!"


def shout(name):
    return greet(name).upper()


if __name__ == "__main__":
    print(greet("world"))
