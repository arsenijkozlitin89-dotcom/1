from datetime import datetime

class Post:
    def __init__(self, author):
        self.author = author
        self.timestamp = datetime.now()
        self.likes = 0
        self.bad_words_count = 0
        self.text = ""
        self.comments = []

    def set_text(self, text):
        self.text = text

    def add_comment(self, comment):
        self.comments.append(comment)

    def like(self):
        self.likes += 1

    def __str__(self):
        return (f"Автор: {self.author}\n"
                f"Время: {self.timestamp}\n"
                f"Лайков: {self.likes}\n"
                f"Текст: {self.text}\n"
                f"Комментарии: {self.comments}")

# Тестирование
post = Post("ivan_ivanov")
post.set_text("Всем привет! Это мой первый пост :^")
post.like()
post.like()
post.add_comment("Крутяк")
post.add_comment("Ждем много постов")

print(post)