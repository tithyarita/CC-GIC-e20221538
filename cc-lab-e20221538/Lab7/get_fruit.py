

import json
import requests

# Your API Gateway Invoke URL
url = "https://f3s6fsbyp6.execute-api.us-east-1.amazonaws.com/v1"

# Fruit information
fruit = "Apple"
color = "Red"

# Build the API endpoint
final_url = f"{url}/fruit/{fruit}"

# Send GET request
response = requests.get(
    final_url,
    params={"color": color}
)

print("Status code:", response.status_code)
print(json.dumps(response.json(), indent=4))

