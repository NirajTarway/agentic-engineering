"""Script C. Run it: python broken/c_chained.py   (it is supposed to crash)."""


class ConfigError(Exception):
    pass


def read_port(settings):
    try:
        return int(settings["port"])
    except ValueError as exc:
        raise ConfigError("the port setting is not a number") from exc


def start(settings):
    port = read_port(settings)
    print("listening on", port)


if __name__ == "__main__":
    start({"port": "80 80"})
