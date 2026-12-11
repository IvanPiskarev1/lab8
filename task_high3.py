class UserRepository:
    def __init__(self):
        self._users = {}

    def add(self, user_id, name):
        if user_id in self._users:
            raise ValueError("Пользователь уже существует")

        self._users[user_id] = name
        return True

    def get(self, user_id):
        if user_id not in self._users:
            raise KeyError("Пользователь не найден")

        return self._users[user_id]

    def get_all(self):
        return dict(self._users)

    def update(self, user_id, name):
        if user_id not in self._users:
            raise KeyError("Пользователь не найден")

        self._users[user_id] = name
        return True

    def delete(self, user_id):
        if user_id not in self._users:
            raise KeyError("Пользователь не найден")

        del self._users[user_id]
        return True


repository = UserRepository()

repository.add(1, "Иван")
repository.add(2, "Мария")

print("Все пользователи:")
print(repository.get_all())

print("\nПоиск пользователя:")
print(repository.get(1))

repository.update(1, "Иван Петров")
print("\nПосле изменения:")
print(repository.get_all())

repository.delete(2)
print("\nПосле удаления:")
print(repository.get_all())

users_copy = repository.get_all()
users_copy.clear()

print("\nПосле очистки копии:")
print(repository.get_all())
