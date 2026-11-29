try:
    with open("shyam.txt", 'r') as fp:
        print(fp.read())
except Exception as exc:
    print("shyam.txt does not exist. Let's go ahead", exc)

with open("dele.json", "r") as fp:
    print(fp.read())

