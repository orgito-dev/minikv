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
    elif command == "GET":
        if len(parts) != 2:
            print("Usage: GET key")
        elif (parts [1] in notebook):
            print(notebook[parts[1]])
        else:
            print("Not found")
    else:
        print(f"Unknown command: {command}")
            
    