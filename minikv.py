import json
import os

def save_notebook(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file)

def handle_command(notebook, answer):
    parts = answer.split()
    command = parts[0].upper()
    if command == "SET":
        if len(parts) != 3:
            return "Usage: SET key value"
        notebook[parts[1]] = parts[2]
        save_notebook(notebook, DATA_FILE)
        return "OK"
    
    if command == "GET":
        if len(parts) != 2:
            return "Usage: GET key"
        if parts[1] in notebook:
            return notebook[parts[1]]
        else:
            return "(not found)"

    if command == "DELETE":
        if len(parts) != 2:
            return "Usage: DELETE key"
        if parts[1] in notebook:
            del notebook[parts[1]]
            save_notebook(notebook, DATA_FILE)
            return "OK"
        else:
            return "(not found)"

    return f"Unknown command: {command}"
    
def load_notebook(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return json.load(file)
    else:
        return {}

DATA_FILE = "data.json"

if __name__ == "__main__":
    notebook = load_notebook(DATA_FILE)


if __name__ == "__main__":
    notebook = load_notebook(DATA_FILE)

    while True:
        answer = input("> ")
        parts = answer.split()
        if len(parts) == 0:
            continue
        command = parts[0].upper()
        if command == "EXIT":
            print("Bye")
            break
        print(handle_command(notebook, answer))