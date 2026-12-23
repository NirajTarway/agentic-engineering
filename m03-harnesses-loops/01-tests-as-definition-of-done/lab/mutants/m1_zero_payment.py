def settle_up(balances):
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    owe = sorted(([n, -b] for n, b in balances.items() if b < 0), key=lambda x: (-x[1], x[0]))
    owed = sorted(([n, b] for n, b in balances.items() if b > 0), key=lambda x: (-x[1], x[0]))
    payments, i, j = [], 0, 0
    while i < len(owe) and j < len(owed):
        cents = min(owe[i][1], owed[j][1])
        payments.append((owe[i][0], owed[j][0], cents))
        owe[i][1] -= cents
        owed[j][1] -= cents
        if owe[i][1] == 0:
            i += 1
        elif owed[j][1] == 0:   # BUG: when both reach zero together, only one side moves on
            j += 1
    return payments
