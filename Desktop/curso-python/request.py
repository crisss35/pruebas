
import urllib.request
import json

api_url = "https://jsonplaceholder.typicode.com/posts"

response = urllib.request.urlopen(api_url)
data = response.read()
json_data = json.loads(data.decode("utf-8"))

print(json_data)
response.close()






