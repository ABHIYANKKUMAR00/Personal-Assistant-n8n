import requests


user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/af66fff1-7199-4796-8567-3237f23edacf"

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"])