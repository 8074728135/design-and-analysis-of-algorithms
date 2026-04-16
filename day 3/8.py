words = ["mass","as","hero","superhero"]

res = []

for i in range(len(words)):
    for j in range(len(words)):
        if i != j and words[i] in words[j]:
            res.append(words[i])
            break

print(res)