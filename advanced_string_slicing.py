"""Slicing with negative indexes, which count back from the end of the string."""

#          01234567890123
parrot = "Norwegian Blue"

print(parrot[0:6])     # Norweg
print(parrot[-14:-8])  # Norweg (the same slice using negative indexes)

print(parrot[-4:-2])  # Bl
print(parrot[-4:12])  # Bl (positive and negative indexes can be mixed)

print(parrot[-4:])     # Blue
print(parrot[-14:-5])  # Norwegian
