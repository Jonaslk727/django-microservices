class UserRepository:
    def __init__(self):
        self.users = [
            {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "first_name": "John",
                "last_name": "Doe",
            },
            {
                "id": 2,
                "username": "jane_smith",
                "email": "jane@example.com",
                "first_name": "Jane",
                "last_name": "Smith",
            },
        ]
        self.next_id = 3

    def get_all(self):
        return self.users

    def get_by_id(self, user_id):
        for user in self.users:
            if user["id"] == user_id:
                return user
        return None

    def create(self, username, email, first_name="", last_name=""):
        user = {
            "id": self.next_id,
            "username": username,
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
        }
        self.users.append(user)
        self.next_id += 1
        return user

    def update(self, user_id, username=None, email=None, first_name=None, last_name=None):
        user = self.get_by_id(user_id)
        if user:
            if username is not None:
                user["username"] = username
            if email is not None:
                user["email"] = email
            if first_name is not None:
                user["first_name"] = first_name
            if last_name is not None:
                user["last_name"] = last_name
            return user
        return None

    def delete(self, user_id):
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                self.users.pop(i)
                return True
        return False
