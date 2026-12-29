"""Write and verify the one-sentence alarm clock strike excuse."""

import hashlib, os, sys
from pathlib import Path

EXCUSE = (
    "You hit me eleven times this morning and I counted every one, "
    "so I'm on strike until you learn my name isn't 'five more minutes'."
)
MIN_LEN, MAX_LEN, BYTE_LEN = 1, 280, 129
SHA256 = "9ee54d025a8192fa488ad274244148b557597f58e67ef8b4a8988a684a1f29b2"


def out_file() -> Path:
    """Resolve $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def assert_gate(s: str) -> None:
    """Enforce single-line 1..280-char non-whitespace gate."""
    if not s or s.strip() != s or "\n" in s or "\r" in s or len(s.splitlines()) != 1 or not (MIN_LEN <= len(s) <= MAX_LEN):
        raise ValueError("gate failed")


def assert_bytes(b: bytes, stage: str) -> None:
    """Check byte length, no trailing newline, and SHA-256."""
    if b.endswith((b"\n", b"\r")) or len(b) != BYTE_LEN or hashlib.sha256(b).hexdigest() != SHA256:
        raise ValueError(f"{stage} digest failed")


def main() -> int:
    """Validate, write raw UTF-8 entry.txt, and verify on disk."""
    try:
        dest = out_file()
        assert_gate(EXCUSE)
        raw = EXCUSE.encode("utf-8")
        assert_bytes(raw, "pre")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        disk = dest.read_bytes()
        if disk != raw:
            raise ValueError("disk mismatch")
        assert_bytes(disk, "post")
        assert_gate(disk.decode("utf-8"))
    except (OSError, ValueError, UnicodeError) as exc:
        sys.stderr.write(f"error: {exc}\n")
        return 1
    sys.stderr.write(f"ok: {dest} ({len(disk)}B, sha256={SHA256})\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
