from .root import Root


def init(address: tuple[str, int], password: str | None):
    """
    Initialize the GUI.

    :arg address: IP address and port for MPD.
    :arg password: Password for auth with the MPD server.
    """

    root = Root(address, password)
    root.mainloop()
