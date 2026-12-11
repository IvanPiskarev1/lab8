class UserRepository:
    def __init__(self):
        self.users = {}

    def add(self, user_id, name):
        self.users[user_id] = name
        print("Пользователь добавлен")

    def get(self, user_id):
        return self.users.get(user_id)

    def get_all(self):
        return self.users

    def delete(self, user_id):
        if user_id in self.users:
            del self.users[user_id]
            print("Пользователь удален")
        else:
            print("Пользователь не найден")


repository = UserRepository()

repository.add(1, "Иван")
repository.add(2, "Мария")

print("Все пользователи:")
print(repository.get_all())

print("Поиск пользователя:")
print(repository.get(1))

repository.delete(2)

print("После удаления:")
print(repository.get_all())