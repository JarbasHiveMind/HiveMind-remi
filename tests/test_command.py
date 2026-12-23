"""The `HiveMind-remi` command serves the page."""
import re
import subprocess
import sys
import urllib.request


def test_the_command_serves_the_page(tmp_path):
    process = subprocess.Popen(
        [sys.executable, "-u", "-m", "hivemind_remi"],
        # BROWSER=true: webbrowser runs `true` and opens no window
        env={"HOME": str(tmp_path), "XDG_CONFIG_HOME": str(tmp_path),
             "PATH": "/usr/bin:/bin", "BROWSER": "true"},
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    output = ""
    try:
        for line in process.stdout:
            output += line
            if match := re.search(r"http://127\.0\.0\.1:\d+/", line):
                break
        else:
            raise AssertionError(output)
        with urllib.request.urlopen(match[0], timeout=30) as response:
            page = response.read().decode()
    finally:
        process.kill()
        process.wait()
    assert "<title>HiveMindRemi</title>" in page
    assert ">Access Key<" in page
