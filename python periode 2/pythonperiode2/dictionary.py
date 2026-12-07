woordenboek = {
    "Appel": 3.50,
    "Banaan": 2.50,
    "avocado": 5.50,
}

print(woordenboek["Appel"])

woordenboek["Appel"] = "een rode of groene vrucht"
woordenboek["kiwi"] = "een groen stuk fruit met een harige schil"

print(woordenboek["Appel"])
print(woordenboek["kiwi"])

woordenboek.pop("Appel")


def toevoegenAanwoordenboek(key, value):
    woordenboek[key] = value


toevoegenAanwoordenboek("Dragonfruit", 8)
toevoegenAanwoordenboek("peer", 3.50)

for item in woordenboek.values():
    print(item)