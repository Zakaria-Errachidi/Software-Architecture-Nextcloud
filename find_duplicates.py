'''*import sys, json

if len(sys.argv) != 2:
    sys.exit(print("Usage: " + sys.argv[0] + " cspell.json") or 1)

with open(sys.argv[1], "r") as f:
    words = json.load(f)["words"]
    seen = set()
    duplicates = [x for x in words if x in seen or seen.add(x)]

    if len(duplicates):
        print(*duplicates, sep="\n")
        exit(1)'''


import json

with open("cspell.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Supprimer les doublons (en conservant l'ordre)
seen = set()
words_unique = []
for word in data["words"]:
    if word not in seen:
        seen.add(word)
        words_unique.append(word)

data["words"] = words_unique

with open("cspell.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Doublons supprimés.")
