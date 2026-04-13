import json
import os
from datetime import date

DATA_FILE = "habits.json"

def load_habits():
    """Load habits from JSON file."""
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_habits(habits):
    """Save habits to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(habits, f, indent=4)

def add_habit(habits):
    name = input("Habit name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if name in habits:
        print("Habit already exists.")
        return
    habits[name] = {
        "streak": 0,
        "last_check": None
    }
    print(f"Added habit: {name}")

def check_habit(habits):
    if not habits:
        print("No habits yet. Add one first.")
        return
    print("\nYour habits:")
    for i, name in enumerate(habits.keys(), 1):
        print(f"{i}. {name} (streak: {habits[name]['streak']})")
    try:
        choice = int(input("Which habit to check? Number: "))
        name = list(habits.keys())[choice - 1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return

    today = str(date.today())
    last = habits[name].get("last_check")

    if last == today:
        print(f"You already checked '{name}' today!")
        return

    # Streak logic
    if last is None:
        habits[name]["streak"] = 1
    else:
        last_date = date.fromisoformat(last)
        yesterday = date.today() - date.resolution  # resolution = 1 day
        if last_date == yesterday:
            habits[name]["streak"] += 1
        else:
            habits[name]["streak"] = 1   # reset streak if a day was skipped

    habits[name]["last_check"] = today
    print(f"Checked! '{name}' streak is now {habits[name]['streak']} day(s).")
    save_habits(habits)

def show_progress(habits):
    if not habits:
        print("No habits yet.")
        return
    print("\n--- Habit Progress ---")
    for name, data in habits.items():
        streak = data["streak"]
        last = data["last_check"] or "never"
        print(f"{name}: {streak} day(s) 🔥 (last check: {last})")

def main():
    habits = load_habits()
    while True:
        print("\n===== Habit Tracker =====")
        print("1. Add a new habit")
        print("2. Mark habit as done today")
        print("3. Show all habits with streak")
        print("4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_habit(habits)
            save_habits(habits)
        elif choice == "2":
            check_habit(habits)
        elif choice == "3":
            show_progress(habits)
        elif choice == "4":
            print("Goodbye! Habits saved.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
