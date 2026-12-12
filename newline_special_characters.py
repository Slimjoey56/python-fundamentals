"""Backslashes in strings: escaping them, or using raw strings.

Windows paths contain backslashes, which Python normally treats as the start of
an escape sequence.
"""

# Option 1: escape each backslash by doubling it.
print("C:\\users\\timbuchalka\\notes.txt")

# Option 2: a raw string (r"...") treats backslashes as ordinary characters.
print(r"C:\users\timbuchalka\notes.txt")
