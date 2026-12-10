from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import cast

import pytest
from _vectors import V4

import idcheck as api


def _forged_type(_: object) -> type[int]:
    return int


def _class_must_not_be_read(_: object) -> type[object]:
    raise AssertionError("the object's reported class must not be used")


@pytest.mark.parametrize(
    "class_property",
    [property(_forged_type), property(_class_must_not_be_read)],
    ids=["forged-int", "raising-class"],
)
@pytest.mark.parametrize("option", ["version", "value", "timestamp_ms", "randomness"])
def test_integer_options_check_real_type_without_inspecting_input(
    class_property: property, option: str
) -> None:
    value = cast(int, type("MarkerNotForDiagnostics", (), {"__class__": class_property})())
    with pytest.raises(TypeError, match=rf"^{option} must be an int$"):
        if option == "version":
            api.is_uuid(V4, version=value)
        elif option == "value":
            api.encode_ulid(value)
        elif option == "timestamp_ms":
            api.ulid_from_parts(value, 0)
        else:
            api.ulid_from_parts(0, value)


@pytest.mark.parametrize("arguments", [["validate", V4], ["--help"], ["--version"]])
def test_broken_stdout_returns_one_without_shutdown_diagnostic(arguments: list[str]) -> None:
    src = Path(__file__).resolve().parents[1] / "src"
    with subprocess.Popen(
        [sys.executable, "-S", "-m", "idcheck", *arguments],
        env={**os.environ, "PYTHONPATH": str(src)},
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ) as process:
        assert process.stdout is not None
        assert process.stderr is not None
        process.stdout.close()
        try:
            assert process.wait(timeout=10) == 1
            assert process.stderr.read() == b""
        finally:
            if process.poll() is None:
                process.kill()
