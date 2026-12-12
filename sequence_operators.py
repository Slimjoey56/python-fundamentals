"""Operators that work on strings: +, * and the membership test "in"."""

string1 = "he's "
string2 = "probably "
string3 = "pining "
string4 = "for the "
string5 = "fjords"

# + joins strings.
print(string1 + string2 + string3 + string4 + string5)

# Adjacent string literals are joined automatically, even without +.
print("he's " "probably " "pining " "for the " "fjords")

# * repeats a string.
print("hello " * 5)
print("hello " * (5 + 4))
print("hello " * 5 + "4")  # * is applied before +

# "in" checks whether one string appears inside another.
today = "friday"
print("day" in today)     # True
print("fri" in today)     # True
print("thur" in today)    # False
print("parrot" in today)  # False
