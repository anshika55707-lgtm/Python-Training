"""
Day 02 - String and Array Practice
Topics: slicing, membership, duplicate removal, reverse, palindrome,
vowels/consonants, anagrams, pangrams, substring counting and arrays.
"""

# 1. String slicing
name = "prashant"
print("Full string:", name[:])
print("First character:", name[:1])
print("All except last:", name[:-1])
print("Alternate characters:", name[0:6:2])
print("First five characters:", name[:5])
print("Last two characters:", name[-2:])

# 2. Membership operator
name = "Anshika"
print("\nCharacters in the name:")
for character in name:
    print(character, end=" ")
print()

# 3. Remove duplicate characters while preserving order
name = "prashantjha"
new_name = ""
for character in name:
    if character not in new_name:
        new_name += character
print("\nWithout duplicate characters:", new_name)

# 4. Reverse a string
name = "prashantjha"
reversed_name = ""
for index in range(len(name) - 1, -1, -1):
    reversed_name += name[index]
print("Reversed string:", reversed_name)

# 5. Palindrome check
name = "racecar"
if name == name[::-1]:
    print(name, "is a palindrome")
else:
    print(name, "is not a palindrome")

# 6. Count vowels and consonants (letters only)
name = "anshika"
vowels = 0
consonants = 0
for character in name.lower():
    if character.isalpha():
        if character in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowel count:", vowels)
print("Consonant count:", consonants)

# 7. Find unique vowels in a word
word = "education"
found_vowels = []
for character in word.lower():
    if character in "aeiou" and character not in found_vowels:
        found_vowels.append(character)
print("Unique vowels:", found_vowels)
print("Number of unique vowels:", len(found_vowels))

# 8. Count selected special characters
message = "Hello@Python! #Day2"
special_characters = "@#&%!^*"
count = 0
for character in message:
    if character in special_characters:
        count += 1
print("Special character count:", count)

# 9. Anagram check (case-insensitive; ignores spaces)
first = "Listen"
second = "Silent"
first_clean = first.replace(" ", "").lower()
second_clean = second.replace(" ", "").lower()
if sorted(first_clean) == sorted(second_clean):
    print("The strings are anagrams")
else:
    print("The strings are not anagrams")

# 10. Pangram check
sentence = "The quick brown fox jumps over the lazy dog"
alphabet = "abcdefghijklmnopqrstuvwxyz"
sentence = sentence.lower()
for character in alphabet:
    if character not in sentence:
        print("Not a pangram")
        break
else:
    print("Pangram")

# 11. Count occurrences of a substring, including overlapping matches
string = "aaaa"
substring = "aa"
count = 0
if substring:
    for index in range(len(string) - len(substring) + 1):
        if string[index:index + len(substring)] == substring:
            count += 1
print("Substring count:", count)

# 12. Find maximum and minimum values in an array (Python list)
numbers = [1, 2, 3, 4, 5, 6, 7]
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
