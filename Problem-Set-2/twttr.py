original = input("Input: ")
for vowel in "aeiouAEIOU":
    original = original.replace(vowel, "")
print(f"Output: {original}")