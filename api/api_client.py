import requests

class ApiClient:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com/users"
    def get(self):
        url = self.base_url
        return requests.get(url)
    
