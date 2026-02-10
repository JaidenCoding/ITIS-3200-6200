import os
import hashlib
import json

HASH_FILE_NAME = "hash_table.json"


def hash_file(filepath):
    """Calculates SHA-256 hash of a file's contents."""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"Error hashing file {filepath}: {e}")
        return None


def traverse_directory(directory):
    """Traverses directory and returns dictionary of filepaths and hashes."""
    hash_table = {}

    for root, _, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            file_hash = hash_file(filepath)
            if file_hash:
                hash_table[filepath] = file_hash

    return hash_table


def generate_table():
    directory = input("Enter directory path to hash: ").strip()

    if not os.path.isdir(directory):
        print("Invalid directory path.")
        return

    hash_table = traverse_directory(directory)

    with open(HASH_FILE_NAME, "w") as f:
        json.dump(hash_table, f, indent=4)

    print("Hash table generated.")


def validate_hash():
    if not os.path.exists(HASH_FILE_NAME):
        print("Hash table not found. Generate one first.")
        return

    with open(HASH_FILE_NAME, "r") as f:
        stored_hashes = json.load(f)

    current_hashes = traverse_directory(
        os.path.commonpath(stored_hashes.keys())
    )

    # Check for modified and valid files
    for filepath, old_hash in stored_hashes.items():
        if filepath not in current_hashes:
            print(f"{filepath} was deleted.")
        else:
            new_hash = current_hashes[filepath]
            if new_hash == old_hash:
                print(f"{filepath} hash is valid.")
            else:
                print(f"{filepath} hash is invalid.")

    # Check for new files
    for filepath in current_hashes:
        if filepath not in stored_hashes:
            print(f"{filepath} is a new file.")


def main():
    print("1 - Generate new hash table")
    print("2 - Verify hashes")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        generate_table()
    elif choice == "2":
        validate_hash()
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
