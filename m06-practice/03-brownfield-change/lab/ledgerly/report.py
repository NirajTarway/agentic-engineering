from ledgerly import core, util


def statement(upto=None):
    rows = sorted(core.DATA, key=lambda t: (util.parse_date(t['date']), t['id']))
    lines = []
    running = 0
    for t in rows:
        if upto and util.parse_date(t['date']) > util.parse_date(upto):
            continue
        if t['status'] == 'void':
            lines.append('%3d %s %-20s %10s [%s] VOID' % (t['id'], util.iso(t['date']), t['desc'][:20], util.fmt_money(t['amount']), t['cat']))
            continue
        running = running + t['amount']
        lines.append('%3d %s %-20s %10s [%s]' % (t['id'], util.iso(t['date']), t['desc'][:20], util.fmt_money(t['amount']), t['cat']))
    lines.append('BALANCE: ' + util.fmt_money(round(running, 2)))
    return lines


def by_category():
    # all time, all months
    out = {}
    for t in core.DATA:
        if t['status'] == 'void': continue
        k = t['cat'].lower()
        out[k] = out.get(k, 0) + t['amount']
    for k in out:
        out[k] = round(out[k], 2)
    return dict(sorted(out.items()))


def top_spenders(n=3):
    # biggest single negative transactions
    neg = [t for t in core.DATA if t['amount'] < 0 and t['status'] != 'void']
    neg.sort(key=lambda t: t['amount'])
    return [(t['desc'], t['amount']) for t in neg[:n]]


def cents_report():
    # same as by_category but in cents -- used by the export job (!)
    return {k: util.to_cents(v) for k, v in by_category().items()}
