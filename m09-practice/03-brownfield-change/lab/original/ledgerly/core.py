# core.py -- the ledger. state lives in DATA (global, sorry)
import csv
from ledgerly import util

DATA = []
_next_id = [1]
TAX_RATE = 0.0825
DEFAULT_CAT = 'misc'


def reset():
    global DATA
    DATA = []
    _next_id[0] = 1


def addTx(date, desc, amount, cat=None, status='ok'):
    # amount can be a number or a string like "12.50" or "$1,200.00"
    if isinstance(amount, str):
        amount = amount.replace('$', '').replace(',', '')
        amount = float(amount)
    if cat == None or cat.strip() == '':
        cat = DEFAULT_CAT
    util.parse_date(date)      # blows up on junk
    tx = {'id': _next_id[0], 'date': date, 'desc': desc, 'amount': amount, 'cat': cat.strip(), 'status': status}
    _next_id[0] += 1
    DATA.append(tx)
    return tx['id']


def void(tx_id):
    for t in DATA:
        if t['id'] == tx_id:
            t['status'] = 'void'
            return True
    return False


def get_balance(upto=None):
    total = 0
    for t in DATA:
        if t['status'] == 'void':
            continue
        if upto and util.parse_date(t['date']) > util.parse_date(upto):
            continue
        total += t['amount']
    return round(total, 2)


def with_tax(amount):
    return round(amount * (1 + TAX_RATE), 2)


def load_csv(path):
    n = 0
    with open(path, newline='') as f:
        for row in csv.DictReader(f):
            st = row.get('status') or 'ok'
            addTx(row['date'], row['desc'], row['amount'], row.get('cat'), st)
            n += 1
    return n


def export_csv(path):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['date', 'desc', 'amount', 'cat', 'status'])
        for t in DATA:
            w.writerow([t['date'], t['desc'], t['amount'], t['cat'], t['status']])
    return len(DATA)


def find(text):
    out = []
    for t in DATA:
        if text.lower() in t['desc'].lower() and t['status'] != 'void':
            out.append(t)
    return out
