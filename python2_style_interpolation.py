"""Legacy %-style string formatting from Python 2.

Still valid Python 3 and still seen in older code, but f-strings are preferred
for new code.
"""

age = 24
print("My age is %d years" % age)  # %d formats an integer

major = "years"
minor = "months"
print("My age is %d %s, %d %s" % (age, major, 6, minor))  # %s formats a string

print("PI is approximately %f" % (22 / 7))       # %f: 6 decimal places by default
print("PI is approximately %60.50f" % (22 / 7))  # width 60, 50 decimal places
