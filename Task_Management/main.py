from services.task_manager import TaskManager
from models.task import Task
from utils.validators import validate_not_empty, validate_priority
import os

manager = TaskManager()

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def print_header():
    print("="*50)
    print("          TASK MANAGEMENT SYSTEM")
    print("="*50)

def print_menu():
    print("\n" + "-"*50)
    print("  [1] Add Task")
    print("  [2] List Tasks")
    print("  [3] Update Task")
    print("  [4] Mark Task Completed")
    print("  [5] Delete Task")
    print("  [6] Exit")
    print("-"*50)

while True:
    clear_screen()
    print_header()
    print_menu()

    choice = input("\n→ Choose option (or 'back' to return): ").strip().lower()

    if choice == "back":
        continue

    if choice == "1":
        clear_screen()
        print_header()
        print("\n📝 ADD NEW TASK")
        print("-"*50)
        
        title = input("\nTitle (or 'back' to cancel): ")
        if title.lower() == "back":
            continue
        if not validate_not_empty(title):
            print("❌ Title cannot be empty")
            input("\nPress Enter to continue...")
            continue

        description = input("Description (or 'back' to cancel): ")
        if description.lower() == "back":
            continue

        due_datetime = input("Due Date & Time (YYYY-MM-DD HH:MM) (or 'back' to cancel): ")
        if due_datetime.lower() == "back":
            continue

        priority = input("Priority (Low/Medium/High) (or 'back' to cancel): ")
        if priority.lower() == "back":
            continue

        if not validate_priority(priority):
            print("❌ Invalid priority")
            input("\nPress Enter to continue...")
            continue

        task = Task(title, description, due_datetime, priority)
        if manager.add_task(task):
            print("\n✅ Task added successfully!")
        else:
            print("\n❌ Failed to add task")
        input("\nPress Enter to continue...")

    elif choice == "2":
        clear_screen()
        print_header()
        print("\n📋 ALL TASKS")
        print("-"*50)
        
        tasks = manager.list_tasks()
        if not tasks:
            print("\n⚠️  No tasks found.")
        else:
            print()
            for t in tasks:
                status_icon = "✓" if t['status'] == 'Completed' else "○"
                priority_icon = "🔴" if t['priority'] == 'High' else "🟡" if t['priority'] == 'Medium' else "🟢"
                print(f"{status_icon} [{t['task_id']}] {t['title']}")
                print(f"   {priority_icon} {t['priority']} | {t['status']} | Due: {t['due_date']}")
                print()
        input("\nPress Enter to continue...")

    elif choice == "3":
        clear_screen()
        print_header()
        print("\n✏️  UPDATE TASK")
        print("-"*50)
        
        try:
            task_id = input("\nTask ID to update (or 'back' to cancel): ")
            if task_id.lower() == "back":
                continue
            task_id = int(task_id)

            title = input("New Title (or 'back' to cancel): ")
            if title.lower() == "back":
                continue

            description = input("New Description (or 'back' to cancel): ")
            if description.lower() == "back":
                continue

            due_datetime = input("New Due Date & Time (YYYY-MM-DD HH:MM) (or 'back' to cancel): ")
            if due_datetime.lower() == "back":
                continue

            priority = input("Priority (Low/Medium/High) (or 'back' to cancel): ")
            if priority.lower() == "back":
                continue

            if not validate_not_empty(title) or not validate_priority(priority):
                print("\n❌ Invalid input")
                input("\nPress Enter to continue...")
                continue

            if manager.update_task(task_id, title, description, due_datetime, priority):
                print("\n✅ Task updated successfully!")
            else:
                print("\n❌ Failed to update task")
        except Exception as e:
            print(f"\n❌ Error: {e}")
        input("\nPress Enter to continue...")

    elif choice == "4":
        clear_screen()
        print_header()
        print("\n✓ MARK TASK COMPLETED")
        print("-"*50)
        
        try:
            task_id = input("\nTask ID to mark completed (or 'back' to cancel): ")
            if task_id.lower() == "back":
                continue
            task_id = int(task_id)
            if manager.mark_completed(task_id):
                print("\n✅ Task marked as completed!")
            else:
                print("\n❌ Failed to mark task as completed")
        except Exception as e:
            print(f"\n❌ Error: {e}")
        input("\nPress Enter to continue...")

    elif choice == "5":
        clear_screen()
        print_header()
        print("\n🗑️  DELETE TASK")
        print("-"*50)
        
        try:
            task_id = input("\nTask ID to delete (or 'back' to cancel): ")
            if task_id.lower() == "back":
                continue
            task_id = int(task_id)
            confirm = input(f"Are you sure you want to delete task {task_id}? (yes/no): ")
            if confirm.lower() == "yes":
                if manager.delete_task(task_id):
                    print("\n✅ Task deleted successfully!")
                else:
                    print("\n❌ Failed to delete task")
            else:
                print("\n⚠️  Deletion cancelled")
        except Exception as e:
            print(f"\n❌ Error: {e}")
        input("\nPress Enter to continue...")

    elif choice == "6":
        clear_screen()
        print_header()
        print("\n👋 Thank you for using Task Manager!")
        print("="*50)
        break

    else:
        print("\n❌ Invalid option")
        input("\nPress Enter to continue...")
