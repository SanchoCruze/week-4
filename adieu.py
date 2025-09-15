import inflect

p = inflect.engine()

names = []
try:
    while True:
        name = input("Name: ")
        if name:
            names.append(name)
except EOFError:
    pass
if names:
    for i in range(1, len(names) + 1):
        current_names = names[:i]
        line = p.join(current_names)
        print(f"Adieu, adieu, to {line}")
