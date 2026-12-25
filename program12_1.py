def checkvowel(char):
    if char in ('a', 'e', 'i', 'o', 'u','A','E', 'I', 'O','U',):
        return True
    else:
        return False


def main():
    char = input("Enter the character: ")
    result = checkvowel(char)
    if result == True:
        print("The character is vowel")
    else:
        print("The character is not vowel")

if __name__ == "__main__":
    main()