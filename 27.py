# Program: Fetch HTML content

import requests

url = "https://example.com"
response = requests.get(url)

print(response.text)