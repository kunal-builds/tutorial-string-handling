word = input("EEnter Sentane: ")
Vowels = "aeiou"
count = 0

for ch in word:
    if ch in Vowels:
        count += 1
print("Count Vowels", count)