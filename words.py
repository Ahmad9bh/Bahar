print("Word counter")
text = input("Write a sentence: ")

words = text.lower().split()

print("Number of words:", len(words))
print("Your words:", words)

counts = {}

for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

print("Word counts:")
for word in counts:
    print(word, ":", counts[word])