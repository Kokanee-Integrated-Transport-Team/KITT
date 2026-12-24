"""Stub runner for Windows (scratch tool, not part of the PR): run_stubbed.py plus a table-driven stand-in for
POSIX signals, so the lap's and drive's signal logic runs here. CI (Linux) runs the real thing.
usage: python -X utf8 -B -I run2.py [--list FILE] tests.unit.<module> [...]"""
import sys, types, unittest
for name in ("fcntl", "termios", "pwd", "grp"):
    if name not in sys.modules:
        try:
            __import__(name)
        except ImportError:
            m = types.ModuleType(name)
            m.__getattr__ = (lambda attr: [] if attr == "__all__" else 0)
            sys.modules[name] = m
import signal
_NUMS = {"SIGHUP": 1, "SIGINT": 2, "SIGQUIT": 3, "SIGKILL": 9, "SIGUSR1": 10, "SIGUSR2": 12, "SIGPIPE": 13,
         "SIGALRM": 14, "SIGTERM": 15, "SIGCONT": 18, "SIGTSTP": 20, "SIGTTIN": 21, "SIGTTOU": 22}
if not hasattr(signal, "SIGHUP"):
    for _s, _v in _NUMS.items():
        setattr(signal, _s, _v)
    _table = {}

    class Killed(BaseException):
        """The default action of a signal nobody handles: the process would end."""

    def _signal(sig, handler):
        old = _table.get(int(sig), signal.default_int_handler if int(sig) == 2 else signal.SIG_DFL)
        _table[int(sig)] = handler
        return old

    def _getsignal(sig):
        return _table.get(int(sig), signal.default_int_handler if int(sig) == 2 else signal.SIG_DFL)

    def _raise_signal(sig):
        handler = _getsignal(sig)
        if handler is signal.SIG_IGN:
            return
        if handler is signal.SIG_DFL:
            raise Killed(f"signal {int(sig)} with its default action")
        handler(int(sig), None)

    class _Signals(int):
        @property
        def name(self):
            for n, v in _NUMS.items():
                if v == int(self):
                    return n
            raise ValueError(int(self))

    signal.signal, signal.getsignal, signal.raise_signal = _signal, _getsignal, _raise_signal
    signal.Signals = _Signals
    signal.Killed = Killed
    signal.pthread_kill = lambda ident, sig: _raise_signal(sig)
sys.path.insert(0, ".")
import socket
if not hasattr(socket, "AF_UNIX"):
    # No Unix sockets here: KITT LINK's MUTE socket cannot open, which the lap and drive already handle with a note.
    from services.pi_services import kitt_mute as _km

    def _no_socket(self):
        raise OSError("no AF_UNIX on this host (stub runner)")
    _km.ControlListener.open = _no_socket
    _km.send_request = lambda *a, **k: False
args = sys.argv[1:]
listing = None
if args and args[0] == "--list":
    listing, args = args[1], args[2:]
suite = unittest.defaultTestLoader.loadTestsFromNames(args)
r = unittest.TextTestRunner(verbosity=1).run(suite)
if listing:
    with open(listing, "w", encoding="utf-8") as fh:
        for kind, items in (("FAIL", r.failures), ("ERROR", r.errors)):
            for test, _ in sorted(items, key=lambda x: str(x[0])):
                fh.write(f"{kind} {test.id() if hasattr(test, 'id') else test}\n")
        fh.write(f"ran={r.testsRun} failures={len(r.failures)} errors={len(r.errors)} skipped={len(r.skipped)}\n")
sys.exit(not r.wasSuccessful())
