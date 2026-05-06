import requests

rsponse = requests.get("https://jsonplaceholder.typicode.com/posts")
print(rsponse)
print(rsponse.status_code)
print(rsponse.json())

data = {"name" : 1 , "id" : 23 , "title" : "for test"}
response = requests.post("https://jsonplaceholder.typicode.com/posts" , json = data)
print(response.status_code)
