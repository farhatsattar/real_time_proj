def task():
    tasks = []
    print("-------Welcome To Do App------------")
    total_task = int(input("Enter number of tasks you want to add to the list: "))
    for i in range(1, total_task + 1):
        task_name = input(f"Enter task name {i}: ")
        tasks.append(task_name)
    print(f"Today's tasks are: {tasks}")

    while True:
        operation = int(input("Enter 1-add\n2-update\n3-view\n4-delete\n5-stop/exit\n"))
        if operation == 1:
            add = input("Enter task you want to add: ")
            tasks.append(add)
            print(f"Task '{add}' successfully added.")
        elif operation == 2:
            updated_val = input("Enter task you want to update: ")
            if updated_val in tasks:
                up = input("Enter new task: ")
                ind = tasks.index(updated_val)
                tasks[ind] = up
                print(f"Updated task to '{up}'.")
            else:
                print("Task not found.")
        elif operation == 3:
            print(f"Current tasks: {tasks}")
        elif operation == 4:
            delete_val = input("Enter task you want to delete: ")
            if delete_val in tasks:
                tasks.remove(delete_val)
                print(f"Task '{delete_val}' deleted.")
            else:
                print("Task not found.")
        elif operation == 5:
            print("Exiting To Do App.")
            break
        else:
            print("Invalid operation. Please try again.")

if __name__ == "__main__":
    task()






