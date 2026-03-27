import sys
import logic
import storage
from logic import print_tasks

def main():
    args = sys.argv[1:] # everything after "python cli.py"
    if not args:
        print('No command provided')
        return

    command = args[0]
    if command == "add":
        if len(args) < 2:
            print('Usage: python cli.py add "task text"')
            return
        text = ' '.join(args[1:])
        logic.add_task(text)
        print('Added')

    elif command == "list":
        tasks = storage.load_tasks()
        print_tasks(tasks)
        
    elif command == "remove":
        if len(args) < 2:
            print('Usage: python cli.py remove "task id"')
            return
        logic.remove_task(args[1])
        print('Removed')
        
    elif command == "complete":
        if len(args) < 2:
            print('Usage: python cli.py complete "task id"')
            return
        logic.complete_task(args[1])
        print('Completed')

    elif command == "pending":
        tasks = storage.load_tasks()
        pending = [t for t in tasks if not t["done"]]
        print_tasks(pending)

    elif command == "done":
        tasks = storage.load_tasks()
        done = [t for t in tasks if t["done"]]
        print_tasks(done)

    elif command == "edit":
        if len(args) < 3:
            print('Usage: python todo.py edit <id> "new text"')
            return

        task_id = args[1]
        new_text = " ".join(args[2:])
        updated = logic.edit_task(task_id, new_text)
        print("Updated:", updated)

    elif command == "clear":
        storage.save_tasks([])
        print(f"{logic.GREEN}✓ List is cleared{logic.RESET}")

    else:
        print('Unknown command:', command)

if __name__ == "__main__":
    main()
