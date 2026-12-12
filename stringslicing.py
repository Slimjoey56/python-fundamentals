"""String slicing with start and stop positions.

The syntax is text[start:stop:step]. The slice includes start but stops
*before* stop. Omitting start means "from the beginning"; omitting stop means
"to the end".
"""

#          01234567890123
parrot = "Norwegian Blue"

print(parrot[0:6])  # Norweg
print(parrot[3:5])  # we
print(parrot[0:9])  # Norwegian
print(parrot[:9])   # Norwegian (start defaults to 0)

# Mini challenge: slice out the word "Blue".
print(parrot[10:14])  # Blue
print(parrot[10:])    # Blue (stop defaults to the end)

# Splitting at any index and joining the halves gives back the original string.
print(parrot[:6] + parrot[6:])

print(parrot[:])  # a full slice, i.e. the whole string
