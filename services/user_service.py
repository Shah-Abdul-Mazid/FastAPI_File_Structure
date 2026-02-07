from repositories.user_repository import UserRepository

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def list_users(self):
        return self.repo.get_all()

    def get_user(self, user_id: int):
        return self.repo.get_by_id(user_id)

    def create_user(self, name: str, email: str):
        return self.repo.create({
            "name": name,
            "email": email
        })

    def update_user(self, user_id: int, data: dict):
        return self.repo.update(user_id, data)

    def delete_user(self, user_id: int):
        return self.repo.delete(user_id)
