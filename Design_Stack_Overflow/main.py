
from services.stack_overflow import StackOveflow
from models.question import Question
from models.users import Users

so = StackOveflow()

# create User

user1 = Users(1, "John", "[EMAIL_ADDRESS]")
user2 = Users(2, "Jane", "[EMAIL_ADDRESS]")

so.create_user(user1)
so.create_user(user2)

# post Question

question1 = Question(1, "What is the capital of France?", "What is the capital of France?", user1)
question2 = Question(2, "What is the capital of Germany?", "What is the capital of Germany?", user2)

so.post_question(question1)
so.post_question(question2)

# search by tag

print(so.search_by_tag("France"))

# search by keyword

print(so.search_by_keyword("France"))