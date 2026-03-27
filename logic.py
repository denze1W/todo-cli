import storage
import uuid
from datetime import datetime

RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"

def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        text = task["text"]
        task_id = task["id"]
        created = task["created_at"]
        completed = task["completed_at"]
        if task["done"]:
            status = f"{GREEN}{BOLD}[x]{RESET}"
            print(f"{status} {text}  {CYAN}(id: {task_id}){RESET}  Created at:{created} | Completed at:{completed}")
        else:
            status = f"{YELLOW}{BOLD}[ ]{RESET}"
            print(f"{status} {text}  {CYAN}(id: {task_id}){RESET}  Created at:{created} ")
        
def print_task(task):
    if not task:
        return None

    if task["done"]:
        status = f"{GREEN}{BOLD}[x]{RESET}"
    else:
        status = f"{YELLOW}{BOLD}[ ]{RESET}"
    text = task["text"]
    task_id = task["id"]
    print(f"{status} {text}  {CYAN}(id: {task_id}){RESET}")

def add_task(text: str) -> dict:
    text = text.strip() # strip spacewhite characters
    if not text:
        raise ValueError("task text cannot be empty")
    
    # load tasks from storage.py
    tasks = storage.load_tasks()
    task = {'id': str(uuid.uuid4()),
            'text': text,
            'done': False,
            'created_at': datetime.now().strftime("%Y-%m-%d"),
            'completed_at': None}
    tasks.append(task)
    storage.save_tasks(tasks)
    print_task(task)
    return task

def remove_task(task_id):
    # load tasks from storage.py
    tasks = storage.load_tasks()
    for i, task in enumerate(tasks): # i = index in list
    
        if task.get('id') == task_id:
            removed = tasks.pop(i)
            storage.save_tasks(tasks)
            print_task(task)
            return removed
    return None

def complete_task(task_id):    
    tasks = storage.load_tasks()
    for task in tasks:
        if task.get('id') == task_id:
            task['done'] = True
            task['completed_at'] = datetime.now().isoformat()
            storage.save_tasks(tasks)
            print_task(task)
            return task
    return None

def edit_task(task_id, new_text):
    tasks = storage.load_tasks()
    for task in tasks:
        if task.get('id') == task_id:
            task['text'] = new_text.strip()
            storage.save_tasks(tasks)
            print_task(task)
            return task
    return None




    
    

