def reverse(text):
    result = ""

    for ch in text:
        result = ch + result

    return result

word = input("Enter a string: ")

print("Reversed string:", reverse(word))