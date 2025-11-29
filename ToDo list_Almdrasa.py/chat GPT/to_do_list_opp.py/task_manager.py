# ما الذي تغير؟

# استخدمنا class TaskManager لفصل المهام (إضافة، عرض، إزالة).

# استخدمنا class TodoApp للتفاعل مع المستخدم وتشغيل التطبيق.

# جعل الكود أوضح وأسهل للتوسعة في المستقبل (مثلاً لو أردت حفظ المهام في ملف أو استخدام واجهة رسومية لاحقًا).


# هل تحب أضيف ميزة حفظ المهام في ملف؟
#Updated Code with Classes

class TaskManager:
    def __init__(self):
        # Initialize an empty task list
        self.todo_list = []

    def add_task(self):
        # Prompt the user to enter a new task
        task = input("Enter a task: ")
        self.todo_list.append(task)
        print("Task added.")

    def view_tasks(self):
        # Check if the task list is empty
        if not self.todo_list:
            print("No tasks to display.")
        else:
            # Print all tasks
            for task in self.todo_list:
                print(task)

    def remove_task(self):
        # Check if the task list is empty
        if not self.todo_list:
            print("No tasks to remove.")
        else:
            task = input("Enter the task to remove: ")
            if task in self.todo_list:
                self.todo_list.remove(task)
                print("Task removed.")
            else:
                print("Task not found.")


# class TodoApp:
#     def __init__(self):
#         # Create an instance of TaskManager
#         self.manager = TaskManager()

#     def run(self):
#         # Main loop to keep the app running
#         while True:
#             user_action = input("Enter a command (add, view, remove, exit): ")

#             if user_action == "add":
#                 self.manager.add_task()
#             elif user_action == "view":
#                 self.manager.view_tasks()
#             elif user_action == "remove":
#                 self.manager.remove_task()
#             elif user_action == "exit":
#                 print("Exiting the program.")
#                 break
#             else:
#                 print("Invalid command.")


# # Start the to-do list application
# app = TodoApp()
# app.run()

# # النسخة العربية لل opp

# # تعريف الفئة (الكلاس) المسؤولة عن إدارة المهام
# class TaskManager:
    
#     def __init__(self):
#         # هذه الدالة تُنفذ تلقائيًا عند إنشاء كائن جديد من الفئة
#         # نقوم فيها بتهيئة قائمة المهام كمصفوفة فارغة لتخزين المهام لاحقًا
#         self.todo_list = []

#     def add_task(self):
#         """
#         تضيف مهمة جديدة إلى قائمة المهام.
#         تطلب من المستخدم إدخال نص المهمة، ثم تُضيفها إلى القائمة.
#         """
#         task = input("أدخل المهمة: ")             # يطلب من المستخدم كتابة المهمة
#         self.todo_list.append(task)               # يُضيف المهمة إلى القائمة
#         print("تمت إضافة المهمة.")               # طباعة رسالة لتأكيد الإضافة

#     def view_tasks(self):
#         """
#         تعرض جميع المهام الموجودة في القائمة.
#         إذا كانت القائمة فارغة، يتم إعلام المستخدم.
#         """
#         if not self.todo_list:                    # التحقق إذا كانت القائمة فارغة
#             print("لا توجد مهام لعرضها.")
#         else:
#             for task in self.todo_list:           # التكرار على كل مهمة داخل القائمة
#                 print(task)                       # عرض المهمة

#     def remove_task(self):
#         """
#         تزيل مهمة محددة من قائمة المهام.
#         تطلب من المستخدم إدخال اسم المهمة، ثم تحذفها إذا كانت موجودة.
#         """
#         if not self.todo_list:                    # التحقق من أن القائمة ليست فارغة
#             print("لا توجد مهام لإزالتها.")
#         else:
#             task = input("أدخل المهمة التي تريد إزالتها: ")   # طلب اسم المهمة من المستخدم
#             if task in self.todo_list:            # التحقق إذا كانت المهمة موجودة في القائمة
#                 self.todo_list.remove(task)       # حذف المهمة من القائمة
#                 print("تمت إزالة المهمة.")       # تأكيد الحذف
#             else:
#                 print("لم يتم العثور على المهمة.")  # إذا لم يتم العثور على المهمة

# # تعريف الفئة المسؤولة عن تشغيل التطبيق والتفاعل مع المستخدم
# class TodoApp:
    
#     def __init__(self):
#         """
#         تُنشئ كائن من TaskManager عند بدء التطبيق.
#         هذا الكائن يُستخدم لإدارة المهام.
#         """
#         self.manager = TaskManager()              # ربط التطبيق بإدارة المهام

#     def run(self):
#         """
#         تُشغّل التطبيق وتعرض قائمة الأوامر للمستخدم.
#         يستمر البرنامج في العمل حتى يكتب المستخدم 'exit'.
#         """
#         while True:                               # حلقة لا نهائية حتى يتم كسرها بكلمة exit
#             user_action = input("أدخل أمرًا (add لإضافة، view لعرض، remove لإزالة، exit للخروج): ")

#             if user_action == "add":              # إذا اختار المستخدم إضافة مهمة
#                 self.manager.add_task()
#             elif user_action == "view":           # إذا اختار عرض المهام
#                 self.manager.view_tasks()
#             elif user_action == "remove":         # إذا اختار إزالة مهمة
#                 self.manager.remove_task()
#             elif user_action == "exit":           # إذا اختار الخروج من البرنامج
#                 print("يتم الآن الخروج من البرنامج.")
#                 break                             # إنهاء الحلقة
#             else:
#                 print("أمر غير صالح.")           # في حال إدخال أمر غير معروف

# # تشغيل التطبيق
# app = TodoApp()     # إنشاء كائن من تطبيق المهام
# app.run()           # تشغيل التطبيق