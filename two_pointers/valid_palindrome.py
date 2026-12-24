def isPalindrome(text):
    result = ""
    for ch in text:
        if ch.isalnum():
            result = result + ch.lower()
    return result == result[::-1]
print(isPalindrome("A man, a plan, a canal: Panama"))
print(isPalindrome("race a car"))
print(isPalindrome(" "))

# Intuition
# Do exactly what the problem describes: remove everything that isn't a letter or digit, convert the rest to lowercase, and check whether the result is a palindrome.

# To check whether a string is a palindrome, compare it against its reverse. If the cleaned string equals its reverse, it is a palindrome.

# Algorithm
# Iterate through every character in the input string.
# Keep only alphanumeric characters, converting each to lowercase.
# Build a new "cleaned" string from these characters.
# Reverse the cleaned string.
# Compare the cleaned string with its reverse. If they match, return true.