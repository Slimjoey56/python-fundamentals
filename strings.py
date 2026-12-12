"""Writing string literals and joining strings together."""

# Single and double quotes are interchangeable; pick the one that avoids escaping.
print("Today is a good day to learn Python")
print('Python is fun')
print("Python's strings are easy to use")
print('We can even include "quotes" in strings')

# The + operator concatenates strings.
print("hello" + " world")

greeting = "Hello"
name = input("Please enter your name: ")

# Concatenation adds no spaces, so include one explicitly.
print(greeting + " " + name)
