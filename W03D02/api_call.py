import requests
import csv
response = requests.get("https://jsonplaceholder.typicode.com/users")

print("response", response, type(response))

data = response.json()
print("data", type(data))

parent_level_keys = list(data[0].keys())

print("parent_level_keys", parent_level_keys)


with open("json_ph_users.csv", "w") as fp:
    writer = csv.DictWriter(fp, fieldnames=parent_level_keys)
    writer.writeheader()
    writer.writerows(data)
