import json
import uuid


class TaskNotFoundError(Exception):
    pass

class TaskDuplicateError(Exception):
    pass



class Task:
    def __init__(self, task_id, title, completed = False):
        self.title = title
        self.completed = completed
        self.task_id = task_id
        

class TodoList:
    def __init__(self, file_path, tasks = None):
        self.tasks = tasks if tasks is not None else []
        self.file_path = file_path
        
    def add_task(self , title , completed = False):
        if title.lower() not in [task.title.lower() for task in self.tasks]:
            new_task = Task(str(uuid.uuid4()) , title, completed)
            self.tasks.append(new_task)
            self.save_tasks()
        else:
            raise TaskDuplicateError("The title already exists. please choose another one!")

    def remove_task(self , title):
        task = self.find_task_by_title(title)
        self.tasks.remove(task)
        self.save_tasks()


    def find_task_by_title(self , title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
             return task

        raise TaskNotFoundError("Item not found!")
                

    def save_tasks(self):
        with open(self.file_path, "w") as file:
            normalized_tasks = [task.__dict__  for task in self.tasks]
            json.dump(normalized_tasks ,file, indent=4)

    def view_tasks(self):
        if not self.tasks:
            print("There is no tasks right now. try to add one")
            return
        for i , task in enumerate(self.tasks):
            print(f"{i + 1}. {task.title} is {'done' if task.completed else 'pending'}")

    def load_tasks(self):
        with open(self.file_path , "r") as file:
            unnormalized_tasks = json.load(file)
            normalized_tasks = [Task(task["task_id"] , task['title'] , task['completed']) for task in unnormalized_tasks]
            self.tasks = normalized_tasks

    def toggle_task(self , title):
       
        task = self.find_task_by_title(title)
        task.completed = not task.completed
        self.save_tasks()
        


def get_title():
    while True:
        title = input("Enter the title: ").strip()
        if not title:
          print("you haven't entered the title")
        else:
          return title


def main():

    my_todo_list = TodoList("tasks.txt")
    try:
        my_todo_list.load_tasks()
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        print("Your file is corrupted, please fix it to continue")
        return

    while True:
        command = input("Enter your command between (Add, Remove, View, Toggle, Exit): ").lower().strip()
        
        if command == "add":
            while True:
                try:
                    title = get_title()
                    completed = input("If task is completed type yes otherwise it will be treated as incomplted: ").lower().strip()
                    my_todo_list.add_task(title, completed== "yes")
                    print("Item added successfully")
                    break
                except TaskDuplicateError as error:
                    print(error)
            

        elif command == "remove":
            while True:
                try:
                    title = get_title()
                    my_todo_list.remove_task(title)
                    print("Item removed successfully")
                    break
                except TaskNotFoundError as error:
                    print(error)

        elif command == "view":
            my_todo_list.view_tasks()
           

        elif command == "toggle":
            while True:
                try:
                    title = get_title()
                    my_todo_list.toggle_task(title)
                    print("Item toggled successfully")
                    break
                except TaskNotFoundError as error:
                    print(error)
                
        
        elif command == 'exit':
            break

        else:
            print("Enter a valid command")



if __name__ == "__main__":
    main()