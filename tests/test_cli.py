import os
import subprocess
import sys

import pytest


@pytest.mark.parametrize("source", ["file", "stdin", "dash"])
def test_input_encoding(tmp_path, source):
    html = "<p>6 \u00f7 2</p>".encode("iso-8859-1")
    argv = [sys.executable, "-m", "markdownify.main", "--input-encoding", "iso-8859-1"]
    if source == "file":
        path = tmp_path / "input.html"
        path.write_bytes(html)
        argv.append(str(path))
    elif source == "dash":
        argv.append("-")

    output = subprocess.check_output(
        argv, input=html if source != "file" else b"",
        env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"),
    )
    assert output.decode("utf-8").splitlines() == ["6 \u00f7 2"]
