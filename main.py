import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You sat on me to zip in souvenirs you didn't like, then left me unopened by the door for a week.\n")
