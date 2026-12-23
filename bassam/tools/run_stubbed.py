import sys, types, unittest
for name in ("fcntl", "termios", "pwd", "grp"):
    if name not in sys.modules:
        try: __import__(name)
        except ImportError:
            m = types.ModuleType(name)
            m.__getattr__ = (lambda attr: [] if attr == "__all__" else 0)
            sys.modules[name] = m
import signal
for _s, _v in (("SIGHUP", 1), ("SIGQUIT", 3), ("SIGALRM", 14), ("SIGUSR1", 10), ("SIGUSR2", 12)):
    if not hasattr(signal, _s): setattr(signal, _s, _v)
sys.path.insert(0, ".")
suite = unittest.defaultTestLoader.loadTestsFromNames(sys.argv[1:])
r = unittest.TextTestRunner(verbosity=1).run(suite)
sys.exit(not r.wasSuccessful())
