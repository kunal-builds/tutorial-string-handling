# 01 Reverse string without slicing.

# word = input("Enter Your Sentance: ").lower()
# rev = ""
# for ch in word:
#     rev = ch + rev
# print("Reversed Sentance: ", rev)


# 02 Check if sentence is palindrome (ignore spaces).

# word = input("Enter Sentance: ").lower()
# word = word.replace(" ", "")

# if word == word[::-1]:
#     print("Palindrome", end="")
# else:
#     print("Not palindrome")

# 03 Count vowels + consonants separately.

word = input("Enter Sentance: ").lower()
vowels = "aeiou"
vowels_count = 0
consontant_count = 0

for ch in word:
    if ch.isalpha():
        if ch in vowels:
            vowels_count += 1
        else:
            consontant_count += 1

print("Total Vowels: ", vowels_count)
print("Total consontant:", consontant_count)