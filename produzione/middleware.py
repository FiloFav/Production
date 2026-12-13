from django.db import connection, reset_queries

class QueryCountMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        reset_queries() 
        response = self.get_response(request)
        query_count = len(connection.queries)
        print(f"Number of queries executed: {query_count}")
        return response