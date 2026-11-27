# MY TASK MANAGER PROJECT

from datetime import datetime 
from datetime import date
import json

class Task:
    def __init__(self, title, description, deadline, category):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.comp_status = False
        self.category = category

    def __str__(self):
        return f"{self.title}: {self.description}, deadline - {self.deadline}, completed_status: {self.comp_status}"

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.priority_tasks = []
        
      
    def add_task(self):
        ques1 = input("Enter task title: ")
        ques2 = input("Enter task description: ").capitalize()
        while True:
            try:
                ques3 = input("Enter a deadline date: ")
                ques3_pro = datetime.strptime(ques3, "%d/%m/%Y").date()
                ques3_promax = datetime.today().date()
                if ques3_pro < ques3_promax:
                    print("Enter a current date")
                else:
                    break
            except ValueError:
                print("Error! invalid date")

        ques4 = input("Enter the category: ")
        butter = Task(ques1, ques2, ques3_pro, ques4)
        self.tasks.append(butter)
        
        
    def view_tasks(self):
        print("_________TO-DO LIST_________")
        for task in self.tasks:
            print(task)

    def set_priority(self):
        found = False
        freegel = input("Enter a task in your priority list: ")
        for task in self.tasks:
            if freegel == task.title:
                if task not in self.priority_tasks:
                    self.priority_tasks.append(task)
                    print("Task added to your top list")
                else:
                    print("Task has already been added")
                found = True
                break
        if not found:
            print("Task was not found in your To-do list")
       
    def view_priority(self):
        print("----------MY PRIORITY TASKS----------")
        for task in self.priority_tasks:
            print(task)

    def save_tasks(self, file):
       lm = []
       for task in self.tasks:
            lm.append({'title':task.title,
                        'description':task.description,
                        'deadline':task.deadline.isoformat(),
                        'completed_status':task.comp_status,
                        'category':task.category
                        })
            with open(file, 'w', encoding="utf-8") as f:
                json.dump(lm, f, indent=4)

    def load_tasks(self, file):
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for task in data:
                new_task = Task(
                    task["title"],
                    task["description"],
                    date.fromisoformat(task["deadline"]),
                    task["category"]
                    )
                new_task.comp_status = task["completed_status"]
                self.tasks.append(new_task)
                

    def completed(self):
        found = False
        lemon = input("Enter a completed task: ")
        for task in self.tasks:
            if lemon == task.title:
                task.comp_status = True
                print("This task is completed")
                found = True
                break
        if not found:
            print("task does not exist")

    def filter_tasks(self):
        bluey = input("Enter a category you want to filter: ")
        for task in self.tasks:
           if bluey == task.category:
                print(task)

    def del_task(self):
        milkose = input("Enter a task to delete: ")
        for task in self.tasks:
            if milkose == task.title:
                self.tasks.remove(task)
                break

def main():
    is_running = True

    redo = TaskManager()

    redo.load_tasks('to_do')

    while is_running:
        print("1. Add a task")
        print("2. View tasks")
        print("3. Set priority tasks")
        print("4. View priority")
        print("5. Delete a task")
        print("6. Add a completed task")
        print("7. Filter task")
        print("8. Save task")
        print("9. Exit")

        my_choice = input("Enter a task you want to perform (1-9): ")

        if my_choice == '1':
            redo.add_task()
        elif my_choice == '2':
            redo.view_tasks()
        elif my_choice == '3':
            redo.set_priority()
        elif my_choice == '4':
            redo.view_priority()
        elif my_choice == '5':
            redo.del_task()
        elif my_choice == '6':
            redo.completed()
        elif my_choice == '7':
            redo.filter_tasks()
        elif my_choice == '8':
            redo.save_tasks('to_do')
        elif my_choice == '9':
            is_running = False
        else:
            print("Invalid input")

if __name__ == '__main__':
    main()