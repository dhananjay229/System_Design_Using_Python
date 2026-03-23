
class Vote:
    def __init__(self, vote_id, user_id, vote_type):
        self.vote_id = vote_id
        self.user_id = user_id
        self.vote_type = vote_type
        self.created_at = datetime.now()
        