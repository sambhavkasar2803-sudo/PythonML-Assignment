#Write a program which accepts one character and checks whether it is vowel or consonant.


def CheckVowel(ch):
    if ch in 'aeiouAEIOU':
        return True
    else:
        return False


def main():
    ch = input("Enter a character: ")

    if len(ch) != 1 or not ch.isalpha():
        print("Invalid Character")
    elif CheckVowel(ch):
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()

