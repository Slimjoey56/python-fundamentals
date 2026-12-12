"""Variables and dynamic typing.

A Python variable is a name bound to a value. The same name can later refer to
a value of a different type, because types belong to values, not to variables.
"""

age = 24
name = "Joey"
print(age)
print(type(age))  # <class 'int'>

# Re-binding the same name to a string is allowed.
age = "2 years"
print(age)
print(type(age))  # <class 'str'>
