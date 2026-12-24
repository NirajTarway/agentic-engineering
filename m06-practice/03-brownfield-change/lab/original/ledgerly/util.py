# helpers (mostly copied from the old script)
import re

MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']


def parse_date(s):
    s = s.strip()
    m = re.match(r'^(\d{4})-(\d{1,2})-(\d{1,2})$', s)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.match(r'^(\d{1,2})/(\d{1,2})/(\d{2,4})$', s)
    if m:
        y = int(m.group(3))
        if y < 100: y = y + 2000
        return (y, int(m.group(2)), int(m.group(1)))   # day first!
    raise ValueError('bad date: ' + s)


def iso(d):
    t = parse_date(d)
    return '%04d-%02d-%02d' % t


def to_cents(x):
    return int(round(x * 100))


def fmt_money(x):
    if x < 0:
        return '(%.2f)' % abs(x)
    return '%.2f' % x


def month_name(n):
    return MONTHS[n - 1]
