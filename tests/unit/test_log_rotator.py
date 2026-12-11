from pathlib import Path

import pytest

from src.log_rotator import LogRotator

pytestmark = pytest.mark.unit


def test_should_rotate_log_file_when_limit_exceeded(tmp_path: Path) -> None:
    log_file = tmp_path / "app.log"
    rotator = LogRotator(log_file, max_bytes=50, max_rotations=3)

    rotator.append_log("Line 1: 0123456789ABCDEF")
    rotator.append_log("Line 2: 0123456789ABCDEF")
    rotator.append_log("Line 3: 0123456789ABCDEF")  # Triggers rotation

    assert log_file.exists()
    assert (tmp_path / "app.log.1").exists()


def test_should_perform_four_consecutive_rotations_and_discard_oldest(tmp_path: Path) -> None:
    log_file = tmp_path / "app.log"
    rotator = LogRotator(log_file, max_bytes=30, max_rotations=3)

    # 4 rotations triggered consecutively
    for i in range(1, 6):
        rotator.append_log(f"Batch message number {i}")

    # Check that app.log, app.log.1, app.log.2, app.log.3 exist
    assert log_file.exists()
    assert (tmp_path / "app.log.1").exists()
    assert (tmp_path / "app.log.2").exists()
    assert (tmp_path / "app.log.3").exists()

    # app.log.4 must NOT exist because max_rotations is 3
    assert not (tmp_path / "app.log.4").exists()
