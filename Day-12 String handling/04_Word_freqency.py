sentance = input("Enter Sentance: ").lower()
Words = sentance.split()
freq = {}

for Words, count in freq.items():
    if Words in freq:
        freq[Words] += 1
    else:
        freq[Words] = 1

print(f"{Words}: {freq}")