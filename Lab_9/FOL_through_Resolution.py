
from itertools import combinations

def resolve(c1, c2):
    result = set()

    for x in c1:
        opposite = x[1:] if x.startswith("~") else "~" + x

        if opposite in c2:
            clause = (c1 | c2) - {x, opposite}
            result.add(frozenset(clause))

    return result


def show(c):
    if not c:
        return "{}"
    return "{" + ", ".join(sorted(c)) + "}"


clauses = [
    frozenset(["~P", "~Q"]),
    frozenset(["P", "~Q"]),
    frozenset(["Q", "R"]),
    frozenset(["~R"])
]

print("Initial Clauses:")
for c in clauses:
    print(show(c))

new = set()

for c1, c2 in combinations(clauses, 2):
    new.update(resolve(c1, c2))

new.discard(frozenset())

print("\nStep 1: New Clauses")

order = [["Q"], ["P", "R"], ["~Q"], ["R", "~P"]]

for c in order:
    if frozenset(c) in new:
        print(show(frozenset(c)))

print("\nStep 2: Checking for Empty Clause")

found = False

for c1, c2 in combinations(new, 2):
    result = resolve(c1, c2)

    if frozenset() in result:
        print("Resolving:", show(c1), "and", show(c2))
        print("Empty Clause Derived: {}")
        found = True
        break

if found:
    print("\nRESULT: KB entails R -> TRUE")
else:
    print("\nRESULT: KB does not entail R -> FALSE")
