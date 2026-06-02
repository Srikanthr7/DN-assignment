from datetime import datetime

class Task:
    def __init__(self, name, due_date, priority):
        self.name = name
        self.due_date = datetime.strptime(due_date, "%Y-%m-%d")
        self.priority = priority

class TaskScheduler:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def print_schedule(self):
        sorted_tasks = sorted(self.tasks, key=lambda t: t.due_date)

        print("Task Schedule:")
        for t in sorted_tasks:
            status = "Overdue" if t.due_date < datetime.now() else "Pending"
            print(f"Task: {t.name}, Due: {t.due_date.strftime('%Y-%m-%d')}, "
                  f"Priority: {t.priority}, Status: {status}")

    def show_overdue_tasks(self):
        overdue = [t for t in self.tasks if t.due_date < datetime.now()]

        print("\nOverdue Tasks:")
        for t in overdue:
            print(f"{t.name} (Due: {t.due_date.strftime('%Y-%m-%d')})")

scheduler = TaskScheduler()

scheduler.add_task(Task("Finish report", "2023-10-01", "High"))
scheduler.add_task(Task("Pay bills", "2026-12-31", "Medium"))

scheduler.print_schedule()
scheduler.show_overdue_tasks()