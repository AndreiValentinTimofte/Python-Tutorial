def a(x):
    print("a", x)


def b(x):
    print("b", x)


def c(x):
    print("c", x)


functions = [a, b , c]

# for f in functions:
#     f()


def runner(*functions, param = None):
    for f in functions:
        f(param)


runner(*functions, param = 5)


def runner_args(functions: list, args: list):
    for arg in args:
        for f in functions:
            f(arg)


runner_args(functions, [1, 2, 3])





