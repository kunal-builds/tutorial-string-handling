while True:
    word = input("Enter Your Word: ").lower()

    if word == word[::-1]:
        print("PalinDrome")
    else:
        print("Not a palindrome")