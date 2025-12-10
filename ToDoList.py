def task():
    tasks = []
    print("-----WELCOME TO THE TASK MANAGEMENT APP-----")

    total_task=int(input("enter how many task you want to add = "))
    for i in range(1,total_task +1):
        task_name= input(f"Enter task {i} = ")   #format = enter task 1 = abc
        tasks.append(task_name)
    
    print(f"These are your today's task... {tasks} \n Complete them as soon as possible")

    while True:
        operation = int(input("enter \n 1: Add task \n 2: Update task \n 3: Delete task \n 4: View tasks \n 5: Exit \n"))
        if operation == 1:
            add= input("Enter task you want to add = ")
            tasks.append(add)
            print(f"Task {add} has been successfully added...")
        
        elif operation == 2:
            updated_task = input("enter the task name you want to update = ")
            if updated_task in tasks:
                up= input("enter new task = ")
                ind = tasks.index(updated_task)
                tasks[ind] = up
                print(f"updated task {up}")

        elif operation == 3:
            del_val = input("which task you want to delete = ")
            if del_val not in tasks:
                print("this task is not in list")
            else:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been deleted successfully...")
        
        elif operation == 4:
            print(f"Total tasks = {tasks}")

        elif operation == 5:
            print("Closing the program.....")
            break

        else:
            print("Invalid input")

task()

