class Users:

    def __init__(self,user_id,name,email):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.reputation = 0

    def get_user(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "reputation": self.reputation
        }

    def update_reputation(self,reputation):
        self.reputation += reputation
        