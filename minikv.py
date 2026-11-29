import json
import os

if os.path.exists("data.json"):
    with open("data.json", "r") as file:
        notebook = json.load(file)
else:
    notebook = {}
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
            with open("data.json", "w") as file:
                json.dump(notebook, file)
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
            with open("data.json", "w") as file:
                json.dump(notebook, file)
        else:
            print("(not found)")
    else:
        print(f"Unknown command: {command}")
            
    