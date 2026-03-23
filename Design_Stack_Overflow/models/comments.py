class Comments:

    def __init__(self, comment_id, user_id, comment_text):
        self.comment_id = comment_id
        self.user_id = user_id
        self.comment_text = comment_text
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def vote(self, user_id, vote_id, vote_type):
        self.votes.append(Vote(vote_id, user_id, vote_type))
        