class UserRepository:
    def __init__(self):
        self.users = []
        self._id = 1

    def get_all(self):
        return self.users

    def get_by_id(self, user_id: int):
        return next((u for u in self.users if u["id"] == user_id), None)

    def create(self, user_data: dict):
        user_data["id"] = self._id
        self._id += 1
        self.users.append(user_data)
        return user_data

    def update(self, user_id: int, data: dict):
        user = self.get_by_id(user_id)
        if not user:
            return None
        user.update({k: v for k, v in data.items() if v is not None})
        return user

    def delete(self, user_id: int):
        user = self.get_by_id(user_id)
        if not user:
            return None
        self.users.remove(user)
        return user
