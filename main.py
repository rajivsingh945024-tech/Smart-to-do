

import json
from datetime import datetime

TASK_FILE = "tasks.json"
FLASH_FILE = "flashcards.json"


# ----------------------------
# FILE UTILITIES
# ----------------------------

def load_json(file):
    try:
        with open(file, "r") as f:
            return json.load(f)
    except:
        return []


def save_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


# ----------------------------
# AI PRIORITY SYSTEM
# ----------------------------

def calculate_priority(importance, days_left, difficulty):
    if days_left <= 1:
        urgency = 5
    elif days_left <= 3:
        urgency = 3
    else:
        urgency = 1

    return (importance * 3) + (urgency * 2) - difficulty


# ----------------------------
# TASK FEATURES
# ----------------------------

def add_task():
    name = input("Task name: ")
    importance = int(input("Importance (1-5): "))
    difficulty = int(input("Difficulty (1-5): "))
    deadline = input("Deadline (YYYY-MM-DD): ")

    today = datetime.today()

    try:
        days_left = (datetime.strptime(deadline, "%Y-%m-%d") - today).days
    except:
        print("Invalid date format.")
        return

    priority = calculate_priority(importance, days_left, difficulty)

    task = {
        "name": name,
        "importance": importance,
        "difficulty": difficulty,
        "deadline": deadline,
        "priority": priority,
        "completed": False
    }

    tasks = load_json(TASK_FILE)
    tasks.append(task)
    save_json(TASK_FILE, tasks)

    print("Task added. Priority:", priority)


def show_tasks():
    tasks = load_json(TASK_FILE)

    if not tasks:
        print("No tasks available.")
        return

    tasks.sort(key=lambda x: x["priority"], reverse=True)

    print("\n--- Tasks Sorted by AI Priority ---")
    for i, t in enumerate(tasks):
        status = "Done" if t["completed"] else "Pending"
        print(f"{i+1}. {t['name']} | Priority:{t['priority']} | Deadline:{t['deadline']} | {status}")


def mark_completed():
    tasks = load_json(TASK_FILE)
    show_tasks()

    try:
        num = int(input("Task number: "))
        tasks[num - 1]["completed"] = True
        save_json(TASK_FILE, tasks)
        print("Task marked completed.")
    except:
        print("Invalid choice.")


# ----------------------------
# PRODUCTIVITY SCORE
# ----------------------------

def productivity_score():
    tasks = load_json(TASK_FILE)

    if not tasks:
        print("No tasks yet.")
        return

    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])

    score = (completed / total) * 100

    print("\n--- Productivity Report ---")
    print("Completed:", completed)
    print("Total Tasks:", total)
    print("Productivity Score:", round(score, 2), "%")


# ----------------------------
# FLASHCARD GENERATOR
# ----------------------------

def generate_flashcards():
    text = input("\nEnter paragraph:\n")

    sentences = text.split(".")
    flashcards = load_json(FLASH_FILE)

    new_count = 0

    for s in sentences:
        s = s.strip()
        words = s.split()

        if len(words) > 4:
            keyword = words[0]
            question = f"What is {keyword}?"
            answer = s

            card = {"question": question, "answer": answer}
            flashcards.append(card)
            new_count += 1

    save_json(FLASH_FILE, flashcards)

    print("Flashcards saved:", new_count)


# ----------------------------
# QUIZ MODE
# ----------------------------

def quiz_mode():
    flashcards = load_json(FLASH_FILE)

    if not flashcards:
        print("No flashcards available.")
        return

    score = 0

    print("\n--- Quiz Mode ---")

    for card in flashcards:
        print("\nQ:", card["question"])
        input("Press Enter to show answer...")
        print("A:", card["answer"])

        result = input("Did you get it right? (y/n): ").lower()
        if result == "y":
            score += 1

    print("\nFinal Score:", score, "/", len(flashcards))


# ----------------------------
# SMART STUDY SCHEDULE
# ----------------------------

def generate_study_schedule():
    tasks = load_json(TASK_FILE)

    pending = [t for t in tasks if not t["completed"]]

    if not pending:
        print("No pending tasks.")
        return

    pending.sort(key=lambda x: x["priority"], reverse=True)

    print("\n--- Today's Smart Study Plan ---")

    total_hours = 6
    used_hours = 0

    for task in pending:
        if used_hours >= total_hours:
            break

        hours = min(2, total_hours - used_hours)
        print(f"{task['name']} -> Study {hours} hour(s)")
        used_hours += hours


# ----------------------------
# DEADLINE ALERT SYSTEM
# ----------------------------

def deadline_alert():
    tasks = load_json(TASK_FILE)
    today = datetime.today()

    print("\n--- Deadline Alerts ---")

    for task in tasks:
        if task["completed"]:
            continue

        days_left = (datetime.strptime(task["deadline"], "%Y-%m-%d") - today).days

        if days_left <= 1:
            print(f"URGENT: {task['name']} due soon!")
        elif days_left <= 3:
            print(f"Reminder: {task['name']} due in {days_left} days")


# ----------------------------
# DIFFICULTY PREDICTION
# ----------------------------

def predict_difficulty():
    tasks = load_json(TASK_FILE)

    completed = [t for t in tasks if t["completed"]]

    if not completed:
        print("Not enough data for prediction.")
        return

    avg_difficulty = sum(t["difficulty"] for t in completed) / len(completed)

    print("\n--- AI Difficulty Prediction ---")
    print("Average completed difficulty:", round(avg_difficulty, 2))

    if avg_difficulty >= 4:
        print("You handle hard tasks well.")
    elif avg_difficulty >= 2:
        print("You prefer medium tasks.")
    else:
        print("You mostly complete easy tasks.")


# ----------------------------
# MAIN MENU
# ----------------------------

def main():
    while True:
        print("\n===== SMART AI STUDY ASSISTANT =====")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Mark Task Completed")
        print("4. Productivity Score")
        print("5. Generate Flashcards")
        print("6. Quiz Mode")
        print("7. Generate Study Schedule")
        print("8. Check Deadline Alerts")
        print("9. Difficulty Prediction")
        print("10. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            productivity_score()
        elif choice == "5":
            generate_flashcards()
        elif choice == "6":
            quiz_mode()
        elif choice == "7":
            generate_study_schedule()
        elif choice == "8":
            deadline_alert()
        elif choice == "9":
            predict_difficulty()
        elif choice == "10":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
