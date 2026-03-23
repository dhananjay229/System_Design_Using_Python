import time

class Question:

    def __init__(self, question_id, title, description, author):
        self.question_id = question_id
        self.title = title
        self.description = description
        self.author = author
        self.answer = []
        self.comments = []
        self.votes = []
        self.created_at = time.time()
        self.updated_at = time.time()

    def answer(self, user_id, answer_id, answer_text):
        self.answer.append(Answer(answer_id, user_id, answer_text))

    def comment(self, user_id, comment_id, comment_text):
        self.comments.append(Comment(comment_id, user_id, comment_text))

    def vote(self, user_id, vote_id, vote_type):
        self.votes.append(Vote(vote_id, user_id, vote_type))
