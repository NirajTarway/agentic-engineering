"""Script B. Run it: python broken/b_typeerror.py   (it is supposed to crash)."""


def parse_row(row):
    name, amount = row.split(",")
    return name, amount.strip()


def add_all(values):
    total = 0
    for value in values:
        total = total + value
    return total


def main():
    rows = ["Asha, 500", "Ben, 250"]
    amounts = [parse_row(r)[1] for r in rows]
    print(add_all(amounts))


if __name__ == "__main__":
    main()
