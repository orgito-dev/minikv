import json
import os

def save_notebook(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file)

def load_notebook(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return json.load(file)
    else:
        return {}

DATA_FILE = "data.json"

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
    elif command == "SET":
        if len(parts) != 3:
            print("Usage: SET key value")
        else:
            notebook [parts[1]] = parts[2]
            print("OK")
            save_notebook(notebook, DATA_FILE)
    elif command == "GET":
        if len(parts) != 2:
            print("Usage: GET key")
        elif (parts [1] in notebook):
            print(notebook[parts[1]])
        else:
            print("(not found)")
    elif command == "DELETE":
        if len(parts) != 2:
            print("Usage: DELETE key")
        elif (parts [1] in notebook):
            del notebook[parts[1]]
            print("OK")
            save_notebook(notebook, DATA_FILE)
        else:
            print("(not found)")
    else:
        print(f"Unknown command: {command}")
            
    