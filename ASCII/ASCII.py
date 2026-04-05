# ASCII Converter: Text ↔ ASCII

def text_to_ascii(text):
    return ' '.join(str(ord(c)) for c in text)

def ascii_to_text(ascii_input):
    chars = ascii_input.split()
    result = ''
    for num in chars:
        try:
            result += chr(int(num))
        except:
            result += '?'
    return result

# Loop for user interaction
while True:
    print("Choose an option:")
    print("1. Text → ASCII")
    print("2. ASCII → Text")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        text = input("Enter text: ")
        print("ASCII Version:", text_to_ascii(text))

    elif choice == '2':
        ascii_input = input("Enter ASCII numbers (space-separated): ")
        print("Text Version:", ascii_to_text(ascii_input))

    elif choice == '3':
        print("Exiting program... ")
        break

    else:
        print("Invalid choice, try again ")