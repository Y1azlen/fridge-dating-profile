import os
line = "I'm his fridge: three hot sauces, no vegetables, leftovers from last week. He opens me at 3am hoping food spawned. Loyal, optimistic, low maintenance. Date him — I'm tired."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
