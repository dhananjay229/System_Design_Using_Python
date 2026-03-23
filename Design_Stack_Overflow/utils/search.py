class SearchService:

    @staticmethod
    def search_by_tag(questions, tag):
        print("search by tag" + tag)
        return [q for q in questions if tag.lower() in q.title.lower()]

    @staticmethod
    def search_by_keyword(questions, keyword):
        print("search by keyword" + keyword)
        return [q for q in questions if keyword.lower() in q.title.lower() or keyword.lower() in q.description.lower()]