"""Script A. Run it: python broken/a_keyerror.py   (it is supposed to crash)."""

BALANCES = {"Asha": 500, "Ben": -250}


def lookup(name):
    return BALANCES[name]


def report(names):
    lines = []
    for name in names:
        lines.append(f"{name}: {lookup(name)}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report(["Asha", "Ben", "Cy"]))
