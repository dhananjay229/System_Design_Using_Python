from utils.search import SearchService

class StackOveflow:
    def __init__(self):
        self.users = {}
        self.question = {}

    def create_user(self, user):
        self.users[user.user_id] = user
        print("User created: " + user.name)

    def post_question(self, question):
        self.question[question.question_id] = question
        print("Question posted: " + question.title)
    
    def search_by_tag(self, tag):
        return SearchService.search_by_tag(self.question.values(), tag)
    
    def search_by_keyword(self, keyword):
        return SearchService.search_by_keyword(self.question.values(), keyword)
    