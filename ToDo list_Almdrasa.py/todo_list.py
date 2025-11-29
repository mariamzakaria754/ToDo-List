print("TO-DO LIST")

todo_list =[]
# Ask the user to write a command(add, view, remove, exit)
while (True):
      user_action = input("Enter a task (add, view, mark, remove, exit):   ") 

# commend == add
      if (user_action) == "add":
            task = input("Enter a task:   ") 
            todo_list.append(task)
            print("task added. ")

# commend == view
      elif (user_action == "view" ):
           if not todo_list:
            print("no tasks to display. ")
           else:
               for task in todo_list :
                    print(task)
# commend == mark
      elif (user_action) == "mark":
            if not todo_list:
              print("no tasks to mark ")
            else:
                task_mark = input("Enter a task:   ") 
                print( task_mark + ": checked")
            
            for task in todo_list :
                    print(task + ": unchecked")
           
           

# command == remove
      elif (user_action) == "remove":
            if not todo_list:
              print("no tasks to remove. ")
            else:
                 task = input("Enter a task:   ") 
            if task in todo_list:
                todo_list.remove(task)
                print("task removed")
            else:
                print("task not found")
# command == exit
      elif (user_action) == "exit" :
                break
      else:
         print("invalid command")



         






