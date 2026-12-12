'''
In Python, ord() is a built-in function that takes a single-character string and returns its integer Unicode code point (which matches its ASCII value for standard English characters).

character: A string of length 1. Passing an empty string or more than one character raises a TypeError.

Common Use Cases
- Alphabet math: Finding a letter's position in the alphabet (ord('c') - ord('a') gives 2), which is useful for ciphers (like Caesar ciphers) or hash tables.

- Character range checks: Checking if a character falls within a specific range, such as ord('A') <= ord(char) <= ord('Z').

- Reversing with chr(): Converting back from the integer to the character (chr(65) returns 'A').

'''


alphabet = input("Enter your favourite alphabet: ")

asciialphabet = ord((alphabet))
print(f"Your favourite alphabet {alphabet} in ASCII is {asciialphabet}")