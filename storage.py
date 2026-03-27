from pathlib import Path
import json

path = Path('tasks.json')

def load_tasks():
    if path.exists():
        text = path.read_text()
        tasks = json.loads(text)
        return tasks
    return []
    

def save_tasks(tasks):  
    json_text = json.dumps(tasks, indent=2)
    temp_path = Path('tasks.json.tmp')
    temp_path.write_text(json_text)
    temp_path.replace(path)
    
