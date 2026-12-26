    # @impl M03.F01.I01
    def run_code(self, code: str) -> SandboxResult:
        """在受限子进程中执行一段 Python 代码。"""
        program = self._prelude() + "\n" + code
        env = {
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1",
            "SYSTEMROOT": os.environ.get("SYSTEMROOT", ""),
        }
        try:
            completed = subprocess.run(
                [sys.executable, "-I", "-c", program],
                cwd=str(self.workspace),
                env=env,
                capture_output=True,
                timeout=self.timeout_s,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return SandboxResult("timeout", None, "", "sandbox.timeout", "sandbox.timeout")
        stdout = completed.stdout.decode("utf-8", errors="replace")[: self.max_output_bytes]
        stderr = completed.stderr.decode("utf-8", errors="replace")[: self.max_output_bytes]
        if completed.returncode == 0:
            return SandboxResult("ok", 0, stdout, stderr, "")
        reason = ""
        for marker in (
            "sandbox.path_escape",
            "sandbox.network_blocked",
            "sandbox.subprocess_blocked",
        ):
            if marker in stderr:
                reason = marker
                break
        status = "blocked" if reason else "error"
        return SandboxResult(status, completed.returncode, stdout, stderr, reason)