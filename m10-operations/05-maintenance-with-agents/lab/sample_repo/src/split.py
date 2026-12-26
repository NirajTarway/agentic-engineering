def split(cents, people):
    share, rest = divmod(cents, people)
    return [share + (i < rest) for i in range(people)]
