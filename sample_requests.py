import requests as rq

request = rq.get("https://jsonplaceholder.typicode.com/posts")

#print (request.text)

list_posts = request.json()
post=list_posts[3]
body= post["body"]
print(body)
