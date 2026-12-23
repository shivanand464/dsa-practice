def isPalindrome(text):
    result = ""
    for ch in text:
        if ch.isalnum():
            result = result + ch.lower()
    return result == result[::-1]
print(isPalindrome("A man, a plan, a canal: Panama"))
print(isPalindrome("race a car"))
print(isPalindrome(" "))
