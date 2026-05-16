class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.is_done = False
    def mark_done(self):
        self.is_done = True
    def show_info(self):
        status = "виконано" if self.is_done else "не виконано"
        print("Назва:", self.title)
        print("Опис:", self.description)
        print("Дедлайн:", self.deadline)
        print("Стан:", status)
        print()
class TaskManager:
    def __init__(self):
        self.tasks = []
    def add_task(self, task):
        self.tasks.append(task)
        print("Завдання додано:", task.title)
    def delete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                print("Завдання видалено:", title)
                return
        print("Завдання не знайдено:", title)
    def mark_task_done(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_done()
                print("Завдання виконано:", title)
                return
        print("Завдання не знайдено:", title)
    def show_tasks(self):
        if len(self.tasks) == 0:
            print("Список завдань порожній")
        else:
            print("Список завдань:")
            print()
            for task in self.tasks:
                task.show_info()
manager = TaskManager()
task1 = Task("Вивчити класи", "Повторити тему ООП у Python", "20.05.2026")
task2 = Task("Зробити домашнє завдання", "Створити менеджер завдань", "21.05.2026")
task3 = Task("Завантажити на GitHub", "Додати проєкт у репозиторій", "22.05.2026")
manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)
print()
manager.show_tasks()
manager.mark_task_done("Зробити домашнє завдання")
print()
manager.show_tasks()
manager.delete_task("Вивчити класи")
print()
manager.show_tasks()