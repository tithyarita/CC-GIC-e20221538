
import json
import requests

# Your API Gateway Invoke URL
url = 'https://f3s6fsbyp6.execute-api.us-east-1.amazonaws.com/v1'

# New fruit
new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

# POST: Add fruit
final_url = f'{url}/fruit'

response = requests.post(
    final_url,
    json=new_fruit
)

print("POST Status:", response.status_code)
print("POST Response:")
print(response.text)

# GET: Retrieve the fruit
final_url = f'{url}/fruit/Grapes'

response = requests.get(
    final_url,
    params={'color': 'Green'}
)

print("\nGET Status:", response.status_code)
print("GET Response:")
print(response.text)

