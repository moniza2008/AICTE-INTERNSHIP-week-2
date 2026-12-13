
filename = input("Enter file name: ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    words = len(text.split())
    lines = len(text.splitlines())
    characters = len(text)

    print("Words:", words)
    print("Lines:", lines)
    print("Characters:", characters)

except FileNotFoundError:
    print("File not found")