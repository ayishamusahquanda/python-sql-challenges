def signature(word):
    return "".join(sorted(word))

def group_anagrams(words):
    groups = {}
    for word in words:
        key = signature(word)
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return groups

result = group_anagrams(["listen", "silent", "enlist", "google", "gogole", "cat", "act"])

print(list(result.values()))