# SI, Period 1, Caesar Cipher Practice
# caesar_cipher.py

# FUNCTION encode: shift each letter by 'shift' positions, wrap with % 26, leave others unchanged
def encode(message, shift):
    result = ""
    for char in message:
        if char.isupper():
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        elif char.islower():
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char
    return result

# FUNCTION decode: reuse encode with the shift reversed
def decode(message, shift):
    return encode(message, 26 - (shift % 26))

# FUNCTION main: prompt for choice, message, and shift; loop until shift is a valid integer
def main():
    choice = input("Choose operation (1 for encode, 2 for decode): ")
    message = input("Enter the message: ")
    while True:
        try:
            shift = int(input("Enter the shift value: "))
            break
        except ValueError:
            print("Please enter a whole number for the shift.")

    # DISPLAY the result based on the chosen operation
    if choice == "1":
        print("\nEncoded message: " + encode(message, shift))
    elif choice == "2":
        print("\nDecoded message: " + decode(message, shift))
    else:
        print("Invalid choice. Please run again and enter 1 or 2.")

if __name__ == "__main__":
    main()
