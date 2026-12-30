# def isPalindrome(text):
#     result = ""
#     for ch in text:
#         if ch.isalnum():
#             result = result + ch.lower()
#     return result == result[::-1]
# print(isPalindrome("A man, a plan, a canal: Panama"))
# print(isPalindrome("race a car"))
# print(isPalindrome(" "))

def is_palindrome_two_pointers(text):
    left = 0
    right = len(text)-1
    while left <= right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -=1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left += 1
            right -=1
    return True
print(is_palindrome_two_pointers("A man, a plan, a canal: Panama"))
print(is_palindrome_two_pointers("race a car"))


# Intuition
# Do exactly what the problem describes: remove everything that isn't a letter or digit, convert the rest to lowercase, and check whether the result is a palindrome.

# To check whether a string is a palindrome, compare it against its reverse. If the cleaned string equals its reverse, it is a palindrome.

# Algorithm
# Iterate through every character in the input string.
# Keep only alphanumeric characters, converting each to lowercase.
# Build a new "cleaned" string from these characters.
# Reverse the cleaned string.
# Compare the cleaned string with its reverse. If they match, return true.