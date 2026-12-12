"""f-strings (Python 3.6+): the modern way to format strings.

Any expression inside {} is evaluated and inserted. A format spec can follow a
colon, exactly as with str.format().
"""

age = 25
name = "DmonBowHunter"
print(age)

print(name + f" is {age} years old")

# Expressions are allowed inside the braces.
print(f"Pi is approximately {22 / 7:<12.50f}")

pi = 22 / 7
print(f"Pi is approximately {pi:12.50f}")
