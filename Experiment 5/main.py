"""Experiment 5: String Manipulation and Regular Expressions."""
import re

# 1. String concatenation
first, last = "Python", "Programming"
print(first + " " + last)

# 2. String slicing
text = "PYTHON PROGRAMMING"
print(text[0:6], text[::-1])

# 3. Common string methods
sample = "  python programming  "
print(sample.strip().upper())
print(sample.replace("python", "Java"))
print("one,two,three".split(","))

# 4. Count words
sentence = "Python is easy to learn"
print("Word count:", len(sentence.split()))

# 5. Palindrome string
word = "madam"
print("Palindrome" if word.lower() == word.lower()[::-1] else "Not Palindrome")

# 6. Character frequency
word = "programming"
for char in sorted(set(word)):
    print(char, word.count(char))

# 7. Anagram check
word1, word2 = "listen", "silent"
print("Anagram" if sorted(word1) == sorted(word2) else "Not Anagram")

# 8. Email validation (basic pattern)
email = "student@example.com"
print("Valid Email" if re.fullmatch(r"[\w.-]+@[\w.-]+\.\w{2,}", email) else "Invalid Email")

# 9. Password strength checker
password = "Study@123"
strong = (len(password) >= 8 and re.search(r"[A-Z]", password) and
          re.search(r"[a-z]", password) and re.search(r"\d", password) and
          re.search(r"[^A-Za-z0-9]", password))
print("Strong Password" if strong else "Weak Password")

# 10. Mobile number validation (10 digits)
mobile = "9876543210"
print("Valid Mobile" if re.fullmatch(r"[6-9]\d{9}", mobile) else "Invalid Mobile")

# 11. PAN format validation
pan = "ABCDE1234F"
print("Valid PAN" if re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", pan) else "Invalid PAN")

# 12. Aadhaar format validation (12 digits; format only)
aadhaar = "123456789012"
print("Valid format" if re.fullmatch(r"\d{12}", aadhaar) else "Invalid format")

# 13. URL validation (basic)
url = "https://www.example.com"
print("Valid URL" if re.fullmatch(r"https?://[\w.-]+(?:/\S*)?", url) else "Invalid URL")

# 14. Username validation
username = "student_01"
print("Valid Username" if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{4,14}", username) else "Invalid Username")

# 15. Simple login validation
saved_user, saved_password = "admin", "Admin@123"
entered_user, entered_password = "admin", "Admin@123"
print("Login Successful" if (entered_user == saved_user and entered_password == saved_password) else "Login Failed")
