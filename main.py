line = "Your mom told me you got engaged today, and I typed congratulations six times before realizing I still wanted it to be me."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
