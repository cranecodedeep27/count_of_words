print("Hello git")

s = input()
count_words = 1
for c in s:
    if c == " ":
        count_words += 1
print(count_words)