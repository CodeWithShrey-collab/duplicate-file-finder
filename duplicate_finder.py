import argparse
import hashlib
from pathlib import Path


CHUNK_SIZE = 8192


def file_hash(file_path: Path) -> str:
    hasher = hashlib.sha256()
    with file_path.open("rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            hasher.update(chunk)
    return hasher.hexdigest()


def find_duplicates(folder: Path) -> dict[str, list[Path]]:
    files_by_hash: dict[str, list[Path]] = {}

    for path in folder.rglob("*"):
        if path.is_file():
            try:
                digest = file_hash(path)
            except OSError:
                continue
            files_by_hash.setdefault(digest, []).append(path)

    return {
        digest: paths
        for digest, paths in files_by_hash.items()
        if len(paths) > 1
    }


def print_duplicates(duplicates: dict[str, list[Path]]) -> None:
    if not duplicates:
        print("No duplicate files found.")
        return

    print("Duplicate files found:\n")
    for index, (_, paths) in enumerate(duplicates.items(), start=1):
        print(f"Group {index}:")
        for path in paths:
            print(f"  {path}")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Find duplicate files in a folder using SHA-256 hashing."
    )
    parser.add_argument("folder", help="Folder to scan")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.exists() or not folder.is_dir():
        print("Please provide a valid folder path.")
        return

    duplicates = find_duplicates(folder)
    print_duplicates(duplicates)


if __name__ == "__main__":
    main()
