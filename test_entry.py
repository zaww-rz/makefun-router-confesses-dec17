# SPDX-License-Identifier: MIT
import importlib.util
from pathlib import Path


def _load_main():
    spec = importlib.util.spec_from_file_location(
        "entry_main", Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_entry_is_one_valid_line(tmp_path, monkeypatch):
    module = _load_main()
    monkeypatch.chdir(tmp_path)
    module.main()
    # /output may be writable in the grader; otherwise the fallback is used.
    candidates = [Path("/output/entry.txt"), tmp_path / "output" / "entry.txt"]
    written = next(p for p in candidates if p.exists())
    text = written.read_text(encoding="utf-8")
    assert text.endswith("\n")
    line = text[:-1]
    assert "\n" not in line
    assert 1 <= len(line) <= 280
    assert line.strip()
    assert line == module.ENTRY
