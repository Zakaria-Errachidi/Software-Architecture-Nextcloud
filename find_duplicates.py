import sys, json

if len(sys.argv) != 2:
    sys.exit(print("Usage: " + sys.argv[0] + " cspell.json") or 1)

with open(sys.argv[1], "r") as f:
    words = json.load(f)["words"]
    seen = set()
    duplicates = [x for x in words if x in seen or seen.add(x)]

    if len(duplicates):
        print(*duplicates, sep="\n")
        exit(1)

