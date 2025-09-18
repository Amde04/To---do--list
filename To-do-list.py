# ------------------ CLASS DEFINITION ------------------
class Task:
    def __init__(self, title, level, description):
        # Constructor: initializes the attributes of the task
        self.title = title
        self.level = level
        self.description = description
    
    def __str__(self):
        # String representation of the task (how it will be printed)
        return f"Title: {self.title}, Level: {self.level} \nDescription: {self.description}"


# ------------------ QUICKSORT FUNCTION ------------------
def quicksort(tasks):
    """
    Quicksort algorithm to sort tasks by difficulty level.
    It recursively divides the list around a pivot.
    """
    if len(tasks) <= 1:
        return tasks  # Base case: already sorted
    
    pivot = tasks[len(tasks) // 2]  # Select the middle element as pivot
    left = [t for t in tasks if t.level < pivot.level]   # Elements smaller than pivot
    middle = [t for t in tasks if t.level == pivot.level]  # Equal elements
    right = [t for t in tasks if t.level > pivot.level]  # Elements greater than pivot
    
    # Recursively sort left and right parts, then combine
    return quicksort(left) + middle + quicksort(right)


# ------------------ MAIN PROGRAM ------------------
print("-------------- To-do List --------------")
tasks = []  # Vector of Task objects
option_menu = 0

while option_menu != 4:
    # ----------- MENU OPTIONS -----------
    print("1. Add new task")
    print("2. View all tasks")
    print("3. Delete task")
    print("4. Exit")
    
    option_menu = int(input("Choose an option: "))
   
    # ----------- ADD TASK -----------
    if option_menu == 1:
        title = str(input("Enter the title of the task: "))
        
        print("It's important to specify the difficulty level of the task.")
        level = int(input("Choose the difficulty 1-4 (1 = lowest, 4 = highest): "))
        
        # Input validation (only accepts 1–4)
        while level < 1 or level > 4:
            level = int(input("Invalid. Choose difficulty 1-4 (1 = lowest, 4 = highest): "))

        description = str(input("Enter a description of the task: "))
        
        # Create the Task object and append it to the list
        the_task = Task(title, level, description)
        tasks.append(the_task)

    # ----------- VIEW ALL TASKS -----------
    if option_menu == 2:
        # Sort tasks before displaying
        tasks = quicksort(tasks)
        if not tasks:
            print("No tasks available.")
        else:
            print("\n------ Your Tasks ------")
            for i in tasks:
                print(i)
                print("-----------------------")

    # ----------- DELETE A TASK -----------
    if option_menu == 3:
        delete_task = input("Enter the title of the task to delete: ")
        found = False
        
        # Iterate backwards to safely remove items while looping
        for i in range(len(tasks)-1, -1, -1):  
            if tasks[i].title == delete_task:
                tasks.pop(i)
                found = True
        
        if not found:
            print("You don't have that task in your list.")
