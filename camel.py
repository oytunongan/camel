camel = list(input("camelCase: ").strip())
k = 0
for c in camel:
    if c.isupper():
        camel[k] = c.lower()
        camel.insert(k, "_")
    k += 1
snake = "".join(camel).lower()
print(f"snake_case: {snake}")

