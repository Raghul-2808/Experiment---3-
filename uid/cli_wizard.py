import os
import time


def list_files():
    print("\n--- 📂 Current Files in Directory ---")
    files = [f for f in os.listdir() if f.endswith(".txt")]
    if not files:
        print("(No .txt files found)")
    else:
        for i, f in enumerate(files, 1):
            print(f"{i}. {f}")
    print("-------------------------------------")


def create_file():
    name = input("Enter name for new file (e.g., notes): ").strip()
    if not name.endswith(".txt"): name += ".txt"

    try:
        with open(name, 'w') as f:
            f.write("This is a new file created via CLI.")
        print(f"✅ Success: '{name}' created.")
    except Exception as e:
        print(f"❌ Error: {e}")


def rename_file():
    list_files()
    old_name = input("Enter filename to rename: ").strip()
    if not old_name.endswith(".txt"): old_name += ".txt"

    if not os.path.exists(old_name):
        print("❌ File not found.")
        return

    new_name = input("Enter NEW name: ").strip()
    if not new_name.endswith(".txt"): new_name += ".txt"

    try:
        os.rename(old_name, new_name)
        print(f"✅ Success: Renamed to '{new_name}'")
    except Exception as e:
        print(f"❌ Error: {e}")


def delete_file():
    list_files()
    name = input("Enter filename to DELETE (WARNING: Permanent): ").strip()
    if not name.endswith(".txt"): name += ".txt"

    if os.path.exists(name):
        confirm = input(f"⚠️ Are you sure you want to delete '{name}'? (yes/no): ")
        if confirm.lower() == 'yes':
            os.remove(name)
            print(f"🗑️ Deleted '{name}'")
        else:
            print("🚫 Operation cancelled.")
    else:
        print("❌ File not found.")


def main():
    while True:
        print("\n=== 🛠️ CLI FILE MANAGER ===")
        print("1. List Files")
        print("2. Create File")
        print("3. Rename File")
        print("4. Delete File")
        print("5. Exit")

        choice = input("Select an option (1-5): ")

        if choice == '1':
            list_files()
        elif choice == '2':
            create_file()
        elif choice == '3':
            rename_file()
        elif choice == '4':
            delete_file()
        elif choice == '5':
            print("Exiting...");
            break
        else:
            print("Invalid choice. Try again.")

        time.sleep(1)


if __name__ == "__main__":
    main()