"""Find files exceeding a byte limit in a directory tree. Symlinks are skipped. Exit code 1 means oversized files were found."""

import argparse
from pathlib import Path


def oversized(root, limit):
    root = Path(root)
    if limit < 0 or root.is_symlink() or not root.is_dir():
        raise ValueError("Provide a real directory and a nonnegative limit")
    rows = []
    for path in root.rglob("*"):
        if not path.is_symlink() and path.is_file():
            size = path.stat().st_size
            if size > limit:
                rows.append((size, path.relative_to(root).as_posix()))
    return sorted(rows, key=lambda row: (-row[0], row[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("limit", type=int)
    args = parser.parse_args()
    rows = oversized(args.directory, args.limit)
    for size, name in rows:
        print(f"{size}  {name}")
    return int(bool(rows))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from None
