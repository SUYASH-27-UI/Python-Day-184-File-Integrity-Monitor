
import os
import json
import hashlib

FOLDER = "monitored_files"
MANIFEST = "file_hashes.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def scan_files():
    records = {}

    for root, dirs, files in os.walk(FOLDER):
        dirs.sort()

        for filename in sorted(files):
            path = os.path.join(root, filename)
            relative_path = os.path.relpath(path, FOLDER)

            records[relative_path] = calculate_hash(path)

    return records


def save_baseline():
    records = scan_files()

    with open(MANIFEST, "w") as file:
        json.dump(records, file, indent=4)

    print(f"Baseline saved for {len(records)} files.")


def check_integrity():
    if not os.path.exists(MANIFEST):
        print("No baseline found. Create one first.")
        return

    with open(MANIFEST, "r") as file:
        old_records = json.load(file)

    new_records = scan_files()

    added = set(new_records) - set(old_records)
    deleted = set(old_records) - set(new_records)
    modified = []

    for filename in set(old_records) & set(new_records):
        if old_records[filename] != new_records[filename]:
            modified.append(filename)

    print("\n===== INTEGRITY REPORT =====")

    print("\nAdded Files:")
    print("\n".join(sorted(added)) if added else "None")

    print("\nDeleted Files:")
    print("\n".join(sorted(deleted)) if deleted else "None")

    print("\nModified Files:")
    print("\n".join(sorted(modified)) if modified else "None")

    if not added and not deleted and not modified:
        print("\nAll files are unchanged.")


def main():
    os.makedirs(FOLDER, exist_ok=True)

    while True:
        print("\n===== FILE INTEGRITY MONITOR =====")
        print("1. Create Baseline")
        print("2. Check File Integrity")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            save_baseline()

        elif choice == "2":
            check_integrity()

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
