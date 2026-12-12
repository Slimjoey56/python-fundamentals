"""Escape sequences (\\n, \\t, \\", \\') and triple-quoted strings."""

# \n starts a new line.
split_string = "This string has been\nsplit over\nseveral\nlines"
print(split_string)

# \t inserts a tab.
tabbed_string = "1\t2\t3\t4\t5"
print(tabbed_string)

# Escaping lets a string contain the same quote character that delimits it.
print('The pet shop owner said "No, no, \'e\'s uh,... he\'s resting".')
print("The pet shop owner said \"No, no, 'e's uh,... he's resting\".")

# Triple quotes allow both kinds of quote without any escaping...
print("""The pet shop owner said "No, no, 'e's uh,... he's resting".""")

# ...and can span several lines; the line breaks become part of the string.
another_split_string = """This string has been
split over
several
lines"""
print(another_split_string)
