class Answer:

    def __init__(self, answer_id, question_id, user_id, answer_text):
        self.answer_id = answer_id
        self.question_id = question_id
        self.user_id = user_id
        self.answer_text = answer_text
        self.comments = []
        self.votes = []
        self.created_at = datetime.now()

    def comment(self, user_id, comment_id, comment_text):
        self.comments.append(Comment(comment_id, user_id, comment_text))

    def vote(self, user_id, vote_id, vote_type):
        self.votes.append(Vote(vote_id, user_id, vote_type))
        