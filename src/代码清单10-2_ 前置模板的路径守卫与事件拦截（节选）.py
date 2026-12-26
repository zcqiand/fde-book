def _in_workspace(full):
    return full == _WORKSPACE or full.startswith(_WORKSPACE + _os.sep)

def _check_path(path, write):
    if isinstance(path, int):
        return
    try:
        raw = _os.fspath(path)
    except TypeError:
        return
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", "replace")
    text = str(raw)
    full = _os.path.realpath(_os.path.join(_os.getcwd(), text))
    if _in_workspace(full):
        return
    if not write:
        for root in _STD_ROOTS:
            if full == root or full.startswith(root + _os.sep):
                return
    raise PermissionError("sandbox.path_escape: " + text)

def _hook(event, args):
    if event == "open":
        mode = str(args[1]) if len(args) > 1 and args[1] is not None else "r"
        write = any(ch in mode for ch in "wax+")
        _check_path(args[0], write)
    elif event in ("os.listdir", "os.scandir", "os.remove", "os.rmdir", "os.mkdir", "os.chmod"):
        if args:
            _check_path(args[0], False)
    elif event in ("os.rename", "os.replace"):
        for item in args[:2]:
            _check_path(item, True)
    elif (
        event.startswith("socket.")
        or event.startswith("urllib.")
        or event.startswith("http.client")
    ):
        raise PermissionError("sandbox.network_blocked: " + event)
    elif event in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn"):
        raise PermissionError("sandbox.subprocess_blocked: " + event)

_sys.addaudithook(_hook)