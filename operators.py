"""Arithmetic operators and operator precedence."""

a = 12
b = 3

print(a + b)   # 15
print(a - b)   # 9
print(a * b)   # 36
print(a / b)   # 4.0  true division always returns a float
print(a // b)  # 4    floor division rounds down towards minus infinity
print(a % b)   # 0    modulo: the remainder after floor division

print()

# Precedence: * and / bind tighter than + and -, so these two lines are equal.
print(a + b / 3 - 4 * 12)
print(a + (b / 3) - (4 * 12))

# Parentheses change the order of evaluation; these two lines are also equal.
print((((a + b) / 3) - 4) * 12)
print(((a + b) / 3 - 4) * 12)

# The same calculation broken into named steps is often easier to read.
c = a + b
d = c / 3
e = d - 4
print(e * 12)

print(hex(a))  # 0xc  hexadecimal representation of 12
