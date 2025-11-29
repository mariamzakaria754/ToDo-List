 

# # commend == add
# def add_task(todo_list):
#       if (user_action) == "add":
#             task = input("Enter a task:   ") 
#             todo_list.append(task)
#             print("task added. ")

# def view_tasks(todo_list):
#        if not todo_list:
#             print("no tasks to display. ")
#        else:
#           for task in todo_list :
#             print(task)

# def remove_task(todo_list):
#    if not todo_list:
#       print("no tasks to remove. ")
#    else:
#       task = input("Enter the task to remove:   ") 
#       if task in todo_list:
#              todo_list.remove(task)
#              print("task removed")
#       else:
#             print("task not found")

# todo_list =[]

# while (True):
#       user_action = input("Enter a task (add, view, remove, exit):   ") 
#       if (user_action) == "add":
#         add_task(todo_list)
        
#       elif (user_action == "view" ):
#          view_tasks(todo_list)
#       elif (user_action) == "remove":
#           remove_task(todo_list)
#       elif (user_action) == "exit" :
#             break
#       else:
#          print("invalid command")
# النسخة الانجليزية ب documentation

# Function to add a task to the todo list
def add_task(todo_list):
    # Check if the user's action is to "add"
    if (user_action) == "add":
        # Prompt the user to enter a task to add
        task = input("Enter a task:   ") 
        # Add the task to the todo list
        todo_list.append(task)
        # Confirm that the task has been added
        print("task added. ")

# Function to view all tasks in the todo list
def view_tasks(todo_list):
    # Check if the todo list is empty
    if not todo_list:
        # Inform the user that there are no tasks to display
        print("no tasks to display. ")
    else:
        # Loop through and print each task in the todo list
        for task in todo_list:
            print(task)

# Function to remove a task from the todo list
def remove_task(todo_list):
    # Check if the todo list is empty
    if not todo_list:
        # Inform the user that there are no tasks to remove
        print("no tasks to remove. ")
    else:
        # Prompt the user to enter the task they want to remove
        task = input("Enter the task to remove:   ") 
        # Check if the task exists in the todo list
        if task in todo_list:
            # Remove the task from the todo list
            todo_list.remove(task)
            # Confirm that the task has been removed
            print("task removed")
        else:
            # Inform the user that the task was not found
            print("task not found")

# Initialize an empty todo list
todo_list = []

# Main loop to repeatedly ask the user for input
while (True):
    # Prompt the user to enter a command (add, view, remove, or exit)
    user_action = input("Enter a task (add, view, remove, exit):   ") 

    # If the user's action is to add a task
    if (user_action) == "add":
        # Call the function to add a task
        add_task(todo_list)
    
    # If the user's action is to view all tasks
    elif (user_action == "view"):
        # Call the function to view tasks
        view_tasks(todo_list)

    # If the user's action is to remove a task
    elif (user_action) == "remove":
        # Call the function to remove a task
        remove_task(todo_list)

    # If the user's action is to exit the program
    elif (user_action) == "exit":
        # Break the loop and exit the program
        break

    # If the user enters an invalid command
    else:
        # Inform the user that the command is invalid
        print("invalid command")

# # نسخة بالعربية
# # دالة لإضافة مهمة إلى قائمة المهام
# def add_task(todo_list):
#     # التحقق مما إذا كانت عملية المستخدم هي "إضافة"
#     if (user_action) == "add":
#         # طلب إدخال مهمة من المستخدم
#         task = input("Enter a task:   ") 
#         # إضافة المهمة إلى قائمة المهام
#         todo_list.append(task)
#         # تأكيد أن المهمة تمت إضافتها
#         print("task added. ")

# # دالة لعرض جميع المهام في قائمة المهام
# def view_tasks(todo_list):
#     # التحقق مما إذا كانت قائمة المهام فارغة
#     if not todo_list:
#         # إخبار المستخدم أنه لا توجد مهام لعرضها
#         print("no tasks to display. ")
#     else:
#         # التكرار عبر المهام وطباعتها واحدة تلو الأخرى
#         for task in todo_list:
#             print(task)

# # دالة لإزالة مهمة من قائمة المهام
# def remove_task(todo_list):
#     # التحقق مما إذا كانت قائمة المهام فارغة
#     if not todo_list:
#         # إخبار المستخدم أنه لا توجد مهام لإزالتها
#         print("no tasks to remove. ")
#     else:
#         # طلب إدخال المهمة التي يريد المستخدم إزالتها
#         task = input("Enter the task to remove:   ") 
#         # التحقق مما إذا كانت المهمة موجودة في قائمة المهام
#         if task in todo_list:
#             # إزالة المهمة من قائمة المهام
#             todo_list.remove(task)
#             # تأكيد أن المهمة تم إزالتها
#             print("task removed")
#         else:
#             # إخبار المستخدم أن المهمة غير موجودة
#             print("task not found")

# # تهيئة قائمة المهام كمصفوفة فارغة
# todo_list = []

# # الحلقة الرئيسية لطلب الإدخال من المستخدم بشكل متكرر
# while (True):
#     # طلب إدخال من المستخدم (إضافة، عرض، إزالة، أو خروج)
#     user_action = input("Enter a task (add, view, remove, exit):   ") 

#     # إذا كانت عملية المستخدم هي إضافة مهمة
#     if (user_action) == "add":
#         # استدعاء الدالة لإضافة مهمة
#         add_task(todo_list)
    
#     # إذا كانت عملية المستخدم هي عرض المهام
#     elif (user_action == "view"):
#         # استدعاء الدالة لعرض المهام
#         view_tasks(todo_list)

#     # إذا كانت عملية المستخدم هي إزالة مهمة
#     elif (user_action) == "remove":
#         # استدعاء الدالة لإزالة مهمة
#         remove_task(todo_list)

#     # إذا كانت عملية المستخدم هي خروج من البرنامج
#     elif (user_action) == "exit":
#         # إنهاء الحلقة والخروج من البرنامج
#         break

#     # إذا كان الإدخال غير صحيح
#     else:
#         # إخبار المستخدم أن الأمر غير صحيح
#         print("invalid command")
# # الشرح
# شرح الكود:

# 1. دالة add_task: تضيف مهمة جديدة إلى قائمة المهام إذا اختار المستخدم إضافة مهمة.


# 2. دالة view_tasks: تعرض قائمة المهام للمستخدم إذا كانت هناك مهام.


# 3. دالة remove_task: تسمح للمستخدم بإزالة مهمة من القائمة.


# 4. الحلقة الرئيسية: تطلب من المستخدم اختيار عملية (إضافة، عرض، إزالة، أو خروج) ثم تنفذ الدالة المناسبة بناءً على الاختيار.



# كل جزء في البرنامج مسؤول عن التعامل مع إدخالات المستخدم وتحديث قائمة المهام وفقًا لذلك.
     
