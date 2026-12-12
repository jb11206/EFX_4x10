"""Replay only signed three-star 0035, failed-cut card 0, from its three original inputs."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PINS = {
    "star-failed-physical.py": "ba0ac7160914da8b4e282bb020009dbc898bbd4075c397b804b0a35ea90541ff",
    "star-failed-replay.py": "6438246b357ab6cc1ac7d9398a8133cae3585a04ff9a044510092b35068349f8",
    "star-failed-0-certificate.json.gz": "fdfdf0204a48f1cf407a800a2d975eb387f7b723cba18a4bc6ce902bc96942b4",
}
EXPECTED = "d3f427f4b95cd169bc83b9763be94bad424946154dc812f17714836c87e9f5e9"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def main():
    require(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and not sys.flags.optimize,
            "Use python3 -IBS with assertions enabled")
    require(sys.argv[1:] in (["bind"], ["full"]), "Expected bind or full")
    source = ROOT / "source"
    require(not source.is_symlink() and {p.name for p in source.iterdir()} == set(PINS), "Incorrect source roster")
    for name, pin in PINS.items():
        p = source / name
        require(not p.is_symlink() and p.is_file() and digest(p.read_bytes()) == pin, "Incorrect original input: " + name)
    if sys.argv[1] == "bind":
        print("Three original inputs matched; no price check ran.")
        return
    p = subprocess.run([sys.executable, "-IBS", str(source / "star-failed-replay.py")], cwd=source,
                       stdin=subprocess.DEVNULL, capture_output=True, check=False, env={})
    sys.stdout.buffer.write(p.stdout)
    sys.stderr.buffer.write(p.stderr)
    require(p.returncode == 0 and p.stderr == b"", "Original checker failed")
    require(digest(p.stdout) == EXPECTED, "Original result differs from the earned failed-cut result")

if __name__ == "__main__":
    main()
