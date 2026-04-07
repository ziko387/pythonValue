import requests
#from django.db.models.fields import return_None

url = "https://restcountries.com/v3.1/all?fields=name,capital,currencies"

response = requests.get(url)


if response.status_code == 200:
    data = response.json()
    print(data)

else:
    print(f"error: {response.status_code}")


