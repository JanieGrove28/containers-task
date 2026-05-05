from datetime import datetime, date

# === LOGIN FUNCTIONALITY ===

def login():
    users = {}
    with open("user.txt", "r") as file:
        for line in file:
            username, password = line.strip().split(", ")
            users[username] = password

    while True:
        username = input("Enter your username: ")
        password = input("Enter your password: ")
        if username in users and users[username] == password:
            print("Login successful!")
            return username
        else:
            print("Invalid username or password. Please try again.")


# === REGISTER USER ===

def reg_user():
    with open("user.txt", "r") as file:
        existing_users = [line.split(", ")[0] for line in file]

    while True:
        new_user = input("Enter new username: ")
        if new_user in existing_users:
            print("Username already exists. Please try another.")
            continue

        new_pass = input("Enter new password: ")
        confirm_pass = input("Confirm password: ")
        if new_pass == confirm_pass:
            with open("user.txt", "a") as file:
                file.write(f"{new_user}, {new_pass}\n")
            print("User registered successfully.")
            break
        else:
            print("Passwords do not match. Try again.")


# === ADD TASK ===

def add_task():
    assigned_user = input("Enter the username of the person the task is assigned to: ")
    title = input("Enter the title of the task: ")
    description = input("Enter the description of the task: ")
    due_date = input("Enter the due date (e.g. 25 Dec 2023): ")
    assigned_date = date.today().strftime("%d %b %Y")
    completed = "No"

    with open("tasks.txt", "a") as file:
        file.write(f"{assigned_user}, {title}, {description}, {assigned_date}, {due_date}, {completed}\n")

    print("Task added successfully.")


# === VIEW ALL TASKS ===

def view_all():
    with open("tasks.txt", "r") as file:
        for line in file:
            task = line.strip().split(", ")
            print_task(task)


def print_task(task):
    print(f"Task:\t\t\t{task[1]}")
    print(f"Assigned to:\t\t{task[0]}")
    print(f"Date assigned:\t\t{task[3]}")
    print(f"Due date:\t\t{task[4]}")
    print(f"Task complete?\t\t{task[5]}")
    print(f"Task description:\n  {task[2]}\n")


# === VIEW MY TASKS ===

def view_mine(username):
    with open("tasks.txt", "r") as file:
        tasks = [line.strip().split(", ") for line in file if line.startswith(username + ",")]
    if not tasks:
        print("No tasks assigned to you.")
        return

    for i, task in enumerate(tasks, 1):
        print(f"Task number: {i}")
        print_task(task)


# === GENERATE REPORTS ===

def generate_reports():
    try:
        with open("tasks.txt", "r") as file:
            tasks = [line.strip().split(", ") for line in file]
    except FileNotFoundError:
        print("tasks.txt file not found.")
        return

    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task[5].lower() == "yes")
    uncompleted_tasks = total_tasks - completed_tasks

    # Parse dates with correct format to check overdue
    overdue_tasks = 0
    today = date.today()

    for task in tasks:
        due_date_str = task[4]
        try:
            due_date_obj = datetime.strptime(due_date_str, "%d %b %Y").date()
        except ValueError:
            print(f"Date format error with task due date: {due_date_str}")
            continue
        if due_date_obj < today and task[5].lower() == "no":
            overdue_tasks += 1

    percent_incomplete = (uncompleted_tasks / total_tasks * 100) if total_tasks else 0
    percent_overdue = (overdue_tasks / total_tasks * 100) if total_tasks else 0

    # Write task overview report
    with open("task_overview.txt", "w") as file:
        file.write(f"Total tasks: {total_tasks}\n")
        file.write(f"Completed tasks: {completed_tasks}\n")
        file.write(f"Uncompleted tasks: {uncompleted_tasks}\n")
        file.write(f"Overdue tasks: {overdue_tasks}\n")
        file.write(f"Percentage incomplete: {percent_incomplete:.2f}%\n")
        file.write(f"Percentage overdue: {percent_overdue:.2f}%\n")

    # User overview report
    try:
        with open("user.txt", "r") as file:
            users = [line.strip().split(", ")[0] for line in file]
    except FileNotFoundError:
        print("user.txt file not found.")
        return

    total_users = len(users)

    user_tasks = {user: [] for user in users}
    for task in tasks:
        assigned_user = task[0]
        if assigned_user in user_tasks:
            user_tasks[assigned_user].append(task)

    with open("user_overview.txt", "w") as file:
        file.write(f"Total users: {total_users}\n")
        file.write(f"Total tasks: {total_tasks}\n\n")

        for user in users:
            tasks_for_user = user_tasks.get(user, [])
            total_user_tasks = len(tasks_for_user)
            percent_of_total = (total_user_tasks / total_tasks * 100) if total_tasks else 0
            completed = sum(1 for t in tasks_for_user if t[5].lower() == "yes")
            incomplete = total_user_tasks - completed
            overdue = 0

            for t in tasks_for_user:
                try:
                    due_date_obj = datetime.strptime(t[4], "%d %b %Y").date()
                except ValueError:
                    continue
                if due_date_obj < today and t[5].lower() == "no":
                    overdue += 1

            percent_completed = (completed / total_user_tasks * 100) if total_user_tasks else 0
            percent_incomplete = (incomplete / total_user_tasks * 100) if total_user_tasks else 0
            percent_overdue = (overdue / total_user_tasks * 100) if total_user_tasks else 0

            file.write(f"User: {user}\n")
            file.write(f"  Tasks assigned: {total_user_tasks}\n")
            file.write(f"  Percentage of total tasks: {percent_of_total:.2f}%\n")
            file.write(f"  Percentage completed: {percent_completed:.2f}%\n")
            file.write(f"  Percentage incomplete: {percent_incomplete:.2f}%\n")
            file.write(f"  Percentage overdue: {percent_overdue:.2f}%\n\n")

    print("Reports generated successfully!")


# === DISPLAY STATISTICS ===

def display_statistics():
    try:
        with open("task_overview.txt", "r") as file:
            task_report = file.read()
    except FileNotFoundError:
        generate_reports()
        with open("task_overview.txt", "r") as file:
            task_report = file.read()

    try:
        with open("user_overview.txt", "r") as file:
            user_report = file.read()
    except FileNotFoundError:
        generate_reports()
        with open("user_overview.txt", "r") as file:
            user_report = file.read()

    print("\n--- Task Overview ---")
    print(task_report)
    print("\n--- User Overview ---")
    print(user_report)


# === MAIN MENU AND PROGRAM ===

def main():
    current_user = login()

    while True:
        if current_user == "admin":
            menu = input(
                "\nSelect one of the following options:\n"
                "r - register a user\n"
                "a - add task\n"
                "va - view all tasks\n"
                "vm - view my tasks\n"
                "vc - view completed tasks\n"
                "del - delete a task\n"
                "gr - generate reports\n"
                "ds - display statistics\n"
                "e - exit\n: "
            ).lower()
        else:
            menu = input(
                "\nSelect one of the following options:\n"
                "a - add task\n"
                "va - view all tasks\n"
                "vm - view my tasks\n"
                "e - exit\n: "
            ).lower()

        if menu == "r" and current_user == "admin":
            reg_user()
        elif menu == "a":
            add_task()
        elif menu == "va":
            view_all()
        elif menu == "vm":
            view_mine(current_user)
        elif menu == "gr" and current_user == "admin":
            generate_reports()
        elif menu == "ds" and current_user == "admin":
            display_statistics()
        elif menu == "e":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please try again.")


if __name__ == "__main__":
    main()
