import argparse
import hashlib
from pathlib import Path
from collections import defaultdict


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError):
        return None


def find_duplicates(folder):
    folder = Path(folder)
    files_by_size = defaultdict(list)

    # Step 1: Group files by size
    for file_path in folder.rglob("*"):
        if file_path.is_file():
            try:
                files_by_size[file_path.stat().st_size].append(file_path)
            except OSError:
                continue

    duplicates = []

    # Step 2: Hash only files with matching sizes
    for size, files in files_by_size.items():
        if len(files) < 2:
            continue

        hashes = defaultdict(list)

        for file_path in files:
            file_hash = calculate_hash(file_path)

            if file_hash:
                hashes[file_hash].append(file_path)

        # Step 3: Identify identical files
        for file_hash, matching_files in hashes.items():
            if len(matching_files) > 1:
                duplicates.append({
                    "hash": file_hash,
                    "files": matching_files,
                    "size": size
                })

    return duplicates


def display_duplicates(duplicates):
    print("\n" + "=" * 50)
    print("       SMART DUPLICATE FILE FINDER")
    print("=" * 50)

    if not duplicates:
        print("\nNo duplicate files found.")
        return

    total_wasted = 0

    for index, group in enumerate(duplicates, start=1):
        files = group["files"]
        size = group["size"]

        wasted = size * (len(files) - 1)
        total_wasted += wasted

        print(f"\nGroup {index}")
        print(f"File size: {format_size(size)}")
        print(f"Duplicates: {len(files)}")

        for file_path in files:
            print(f"  - {file_path}")

        print(f"Wasted space: {format_size(wasted)}")

    print("\n" + "=" * 50)
    print(f"Total duplicate groups: {len(duplicates)}")
    print(f"Potential space savings: {format_size(total_wasted)}")


def format_size(size):
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} TB"


def delete_duplicates(duplicates):
    print("\n⚠️  DELETE MODE")
    print("The first file in each group will be kept.")
    print("Other duplicate files will be deleted.")

    confirmation = input("\nType DELETE to continue: ")

    if confirmation != "DELETE":
        print("Deletion cancelled.")
        return

    deleted_count = 0

    for group in duplicates:
        files = group["files"]

        # Keep the first file
        for duplicate in files[1:]:
            try:
                duplicate.unlink()
                print(f"Deleted: {duplicate}")
                deleted_count += 1

            except OSError as error:
                print(f"Could not delete {duplicate}: {error}")

    print(f"\nDeleted {deleted_count} duplicate files.")


def main():
    parser = argparse.ArgumentParser(
        description="Find duplicate files using SHA-256 hashing."
    )

    parser.add_argument(
        "folder",
        help="Folder to scan"
    )

    parser.add_argument(
        "--delete",
        action="store_true",
        help="Delete duplicate files after confirmation"
    )

    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.exists() or not folder.is_dir():
        print("Error: Please provide a valid folder.")
        return

    print("Scanning files...")

    duplicates = find_duplicates(folder)

    display_duplicates(duplicates)

    if args.delete and duplicates:
        delete_duplicates(duplicates)


if __name__ == "__main__":
    main()