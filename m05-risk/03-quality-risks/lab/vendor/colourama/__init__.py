"""Lab stub standing in for the package named in the pull request. Harmless: it only supplies empty strings.
The lab never downloads or installs anything."""


class _Empty:
    def __getattr__(self, name):
        return ""


Fore = Style = _Empty()
