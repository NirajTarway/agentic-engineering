import sys
from ledgerly import core, report, util

USAGE = 'usage: ledgerly [--file F] add DATE DESC AMOUNT [CAT] | balance [UPTO] | statement | void ID | cats | find TEXT | tax AMOUNT'


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) >= 2 and args[0] == '--file':
        core.load_csv(args[1])
        args = args[2:]
    if not args:
        print(USAGE)
        return 2
    cmd = args[0]
    try:
        if cmd == 'add':
            if len(args) < 4:
                print(USAGE)
                return 2
            i = core.addTx(args[1], args[2], args[3], args[4] if len(args) > 4 else None)
            print('added #%d' % i)
        elif cmd == 'balance':
            print('balance: ' + util.fmt_money(core.get_balance(args[1] if len(args) > 1 else None)))
        elif cmd == 'statement':
            for line in report.statement():
                print(line)
        elif cmd == 'void':
            print('voided' if core.void(int(args[1])) else 'no such id')
        elif cmd == 'cats':
            for k, v in report.by_category().items():
                print('%-10s %10s' % (k, util.fmt_money(v)))
        elif cmd == 'find':
            for t in core.find(args[1]):
                print('%d %s' % (t['id'], t['desc']))
        elif cmd == 'tax':
            print('%.2f' % core.with_tax(float(args[1])))
        else:
            print('unknown command: ' + cmd)
            return 2
    except ValueError as e:
        print('error: ' + str(e))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
