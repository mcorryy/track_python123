from pathlib import Path


class LogRotator:
    def __init__(self, log_path: Path, max_bytes: int, max_rotations: int = 3) -> None:
        self.log_path = log_path
        self.max_bytes = max_bytes
        self.max_rotations = max_rotations

    def append_log(self, message: str) -> None:
        line = message + "\n"
        if (
            self.log_path.exists()
            and (self.log_path.stat().st_size + len(line.encode("utf-8"))) > self.max_bytes
        ):
            self._rotate()
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(line)

    def _rotate(self) -> None:
        for i in range(self.max_rotations, 0, -1):
            src = self.log_path if i == 1 else self._rotated_path(i - 1)
            dst = self._rotated_path(i)
            if src.exists():
                src.replace(dst)

    def _rotated_path(self, index: int) -> Path:
        return self.log_path.with_name(f"{self.log_path.name}.{index}")
