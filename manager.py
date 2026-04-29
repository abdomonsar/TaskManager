class TaskManager:
    def __init__(self):
        self.tasks=[]
    #  Add New Task
    def add_tasks(self,task_obj):
        self.tasks.append(task_obj)  
    #  View All Tasks
    def show_tasks(self):
        if not self.tasks:
            print("The list is currently empty")
        else:
            print("To-do list")
            for i, task in enumerate(self.tasks, 1):
                status = "Done!" if task.is_done else "Incomplete"
                print(f"{i}. {task.title} {status}") 
    #  Mark Task as Done            
    def complete_task(self,index) :
        if index - 1 >= 0 and index - 1 < len(self.tasks):
                self.tasks[index - 1].is_done = True
                print(f"Task accomplished: {self.tasks[index - 1].title}")
        else:  
            print("Task number does not exist")  
    #  Delete Task   
    def delete_task(self, index):
         if  index - 1 >= 0 and index - 1 < len(self.tasks):
            removed_task = self.tasks.pop(index - 1)
            print(f"Task deleted: {removed_task.title}")
         else:
            print("The number is incorrect")
    #   Edit Task Title        
    def edit_task(self, index, new_title):
         
        if index - 1 >= 0 and index - 1 < len(self.tasks):
            old_title = self.tasks[index - 1].title
            self.tasks[index - 1].title = new_title
            print(f"“The title has been changed from'{old_title}' TO '{new_title}'")
        else:
            print("Task number does not exist")
        
         