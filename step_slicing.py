"""Slicing with a step: taking every nth character."""

#          01234567890123
parrot = "Norwegian Blue"

print(parrot[0:6:2])  # Nre (every 2nd character)
print(parrot[0:6:3])  # Nw  (every 3rd character)

# Practical use: the separators in this number appear every 4th character,
# starting at index 1, so a step slice extracts them all at once.
number = "9,223;372:036 854,775;807"
separators = number[1::4]
print(separators)  # ,;: ,;

# Replace every separator with a space, then split into the individual numbers.
values = "".join(char if char not in separators else " " for char in number).split()
print([int(value) for value in values])  # [9, 223, 372, 36, 854, 775, 807]
