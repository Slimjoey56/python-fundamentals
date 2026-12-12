"""Negative steps: slicing a string backwards to reverse it."""

letters = "abcdefghijklmnopqrstuvwxyz"

# With a negative step the slice runs from start down towards stop.
# Stop is excluded, so index 0 ("a") is missing here.
backwards = letters[25:0:-1]
print(backwards)  # zyxw...cb

# Mini challenge 1: produce "qpo".
print(letters[16:-13:-1])
print(letters[16:13:-1])  # same result with positive indexes

# Mini challenge 2: produce "edcba".
print(letters[4:-27:-1])
print(letters[4::-1])  # omitting stop runs all the way to the beginning

# Mini challenge 3: the last 8 characters in reverse order ("zyxwvuts").
print(letters[25:-9:-1])
print(letters[-1:17:-1])
print(letters[-1:-9:-1])

# Useful idioms
print(letters[-4:])  # last 4 characters: wxyz
print(letters[-1:])  # last character as a string: z
print(letters[:1])   # first character as a string: a
print(letters[0])    # first character by index: a
