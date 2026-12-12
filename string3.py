"""Negative indexing: counting characters from the end of a string.

parrot[-1] is the last character and parrot[-len(parrot)] is the first.
"""

#          01234567890123
parrot = "Norwegian Blue"
print(parrot)

print(parrot[-1])   # e  (last character)
print(parrot[-14])  # N  (first character)

print()

# Mini challenge: print "we win" using only negative indexes.
print(parrot[-11])  # w
print(parrot[-1])   # e
print(parrot[-5])   # (space)
print(parrot[-11])  # w
print(parrot[-8])   # i
print(parrot[-6])   # n
