from task import Task
from manager import TaskManager

def main():
    manager = TaskManager()
    
    while True:
        print("\n" + "="*25)
        print(" TASK MANAGEMENT SYSTEM ")
        print("="*25)
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Mark Task as Done")
        print("4. Edit Task Title")
        print("5. Delete Task")
        print("6. Exit")
        
        try:
            choice = input("\nSelect an option (1-6): ")
            
            if choice == "1":
                title = input("Enter task title: ")
                new_task = Task(title)
                manager.add_task(new_task)
                
            elif choice == "2":
                manager.show_tasks()
                
            elif choice == "3":
                manager.show_tasks()
                idx = int(input("Enter task number to complete: "))
                manager.complete_task(idx)
                
            elif choice == "4":
                manager.show_tasks()
                idx = int(input("Enter task number to edit: "))
                new_title = input("Enter new title: ")
                manager.edit_task(idx, new_title)
                
            elif choice == "5":
                manager.show_tasks()
                idx = int(input("Enter task number to delete: "))
                manager.delete_task(idx)
                
            elif choice == "6":
                print("Exiting program... Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")
                
        except ValueError:
            print("Invalid input! Please enter a number.")

if __name__ == "__main__":
    main()
