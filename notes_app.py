import json
import os

FILE = "notes.json"


# Load notes
def load_notes():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


# Save notes
def save_notes(notes):
    with open(FILE, "w") as f:
        json.dump(notes, f, indent=4)


# Add note
def add_note(notes):
    title = input("Enter title: ")
    content = input("Enter content: ")

    notes.append({"title": title, "content": content})
    save_notes(notes)
    print("✅ Note added!")


# View notes
def view_notes(notes):
    if not notes:
        print("No notes found.")
        return

    for i, note in enumerate(notes, 1):
        print(f"\n{i}. {note['title']}")
        print(note['content'])


# Search notes
def search_notes(notes):
    keyword = input("Search: ").lower()

    found = False
    for note in notes:
        if keyword in note["title"].lower() or keyword in note["content"].lower():
            print(f"\n🔍 {note['title']}")
            print(note["content"])
            found = True

    if not found:
        print("No matching notes found.")


# Main loop
def main():
    notes = load_notes()

    while True:
        print("\n==== NOTES APP ====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Notes")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_note(notes)
        elif choice == "2":
            view_notes(notes)
        elif choice == "3":
            search_notes(notes)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()