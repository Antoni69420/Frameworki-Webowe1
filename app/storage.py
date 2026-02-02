
class UserStorage:
    def __init__(self):
        self._users = {}
        self._next_id = 1

    def get_all(self):
        return list(self._users.values())

    def get(self, user_id: int):
        return self._users.get(user_id)

    def create(self, name: str, lastname: str):
        user = {"id": self._next_id, "name": name, "lastname": lastname}
        self._users[self._next_id] = user
        self._next_id += 1
        return user

    def patch(self, user_id: int, data: dict) -> bool:
        user = self._users.get(user_id)
        if not user:
            return False
        user.update(data)
        return True

    def put(self, user_id: int, name: str, lastname: str):
        self._users[user_id] = {
            "id": user_id,
            "name": name,
            "lastname": lastname,
        }

    def delete(self, user_id: int) -> bool:
        return self._users.pop(user_id, None) is not None
