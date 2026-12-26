def build_container_run_args(
    workspace: Path,
    code_file: Path,
    image: str = CONTAINER_IMAGE,
) -> list[str]:
    """构造部署版容器沙箱的 docker run 参数（network none / 只读根 / 非 root / 资源限额）。"""
    ws = workspace.resolve()
    target = code_file.resolve()
    if not target.is_relative_to(ws):
        raise ValueError("code_file 必须位于工作区内")
    rel = target.relative_to(ws).as_posix()
    return [
        "docker",
        "run",
        "--rm",
        "-i",
        "--network",
        "none",
        "--read-only",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges:true",
        "--user",
        CONTAINER_USER,
        "--pids-limit",
        "64",
        "--memory",
        "256m",
        "--cpus",
        "0.5",
        "--tmpfs",
        CONTAINER_TMPFS,
        "-v",
        f"{ws}:/workspace:rw",
        "-w",
        "/workspace",
        image,
        "--workspace",
        "/workspace",
        "--code-file",
        rel,
    ]