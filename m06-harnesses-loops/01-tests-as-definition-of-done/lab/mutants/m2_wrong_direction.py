def settle_up(balances):
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    owe = sorted(([n, -b] for n, b in balances.items() if b < 0), key=lambda x: (-x[1], x[0]))
    owed = sorted(([n, b] for n, b in balances.items() if b > 0), key=lambda x: (-x[1], x[0]))
    payments, i, j = [], 0, 0
    while i < len(owe) and j < len(owed):
        cents = min(owe[i][1], owed[j][1])
        payments.append((owed[j][0], owe[i][0], cents))   # BUG: receiver pays the debtor
        owe[i][1] -= cents
        owed[j][1] -= cents
        if owe[i][1] == 0:
            i += 1
        if owed[j][1] == 0:
            j += 1
    return payments
