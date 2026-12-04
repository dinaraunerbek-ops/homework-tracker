class Homework:
    def __init__(self, hw_id, title, subject, deadline, status="Орындалмаған"):
        self.hw_id = hw_id
        self.title = title
        self.subject = subject
        self.deadline = deadline
        self.status = status

    def display(self):
        return (
            f"ID: {self.hw_id} | "
            f"Тақырыбы: {self.title} | "
            f"Пәні: {self.subject} | "
            f"Мерзімі: {self.deadline} | "
            f"Күйі: {self.status}"
        )