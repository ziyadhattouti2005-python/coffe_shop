General_pwd = input("enter the general password: ")

action = input ("do you wanna add or view passwords or exit? (add/view/exit): ").lower()

def add():
    name = input("enter the name of the password: ")
    pwd = input("enter the password: ")

    with open("passwords.txt", "a") as f:
        f.write(f"{name}: {pwd}\n")
    pass

def view():
    pass

if action == "exit":
    
    break

if action == "add":
    add()
    pass


elif action == "view":
    view()
    pass