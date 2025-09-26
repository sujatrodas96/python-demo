import re

print(re.sub(r'\s+', ' ', 'This   is  a   test.'))  # Replace multiple spaces with a single space
# Output: This is a test.

print(re.sub('[aeiou]', '*', 'Hello World'))  # Replace vowels with '*'
# Output: H*ll* W*rld