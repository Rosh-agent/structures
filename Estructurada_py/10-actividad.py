
def preorden(n):
    if n is None:
        return []
    return [n[0]] + preorden(n[1]) + preorden(n[2])


def inorden(n):
    if n is None:
        return []
    return inorden(n[1]) + [n[0]] + inorden(n[2])


def postorden(n):
    if n is None:
        return []
    return postorden(n[1]) + postorden(n[2]) + [n[0]]


arbol = [
    10,
    [5, [3, None, None], [7, None, None]],
    [15, [12, None, None], [18, None, None]]
]


for n in [arbol, [10, None, None], None]:
    print("\nPreorden:", preorden(n))
    print("Inorden:", inorden(n))
    print("Postorden:", postorden(n))
