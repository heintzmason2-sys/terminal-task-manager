class Task:
    def __init__(self,title):
        self.title = title
        self.completed = False

    def complete_task(self):
        self.completed = True
    
    def display_task(self):
        if self.completed:
            status = "Check"
        else:
            status = "X"
        
        print(f"{status} {self.title}")