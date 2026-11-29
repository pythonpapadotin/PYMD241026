import json

with open("json_ph_users_data.json", 'r') as fp:
    content = fp.read()
    print(type(content), len(content))
    converted_content = json.loads(content)
    print(type(converted_content), len(converted_content))

with open("people_in_space.json", 'r') as fp:
    content = fp.read()
    print(type(content), len(content))
    converted_content = json.loads(content)
    print(type(converted_content), len(converted_content))

person = {
    "name": "Dele",
    "address": {"city": "New York", "country": "USA"},
    "skills": ["Databases", "Administration", 'Python'],
    "is_learning_python": True,
    "allergies": None,
}

with open('dele.json', 'w') as fp:
    json.dump(person, fp)
