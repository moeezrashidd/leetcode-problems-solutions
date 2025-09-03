# 58. Length of Last Word
# Easy
# Topics
# premium lock icon
# Companies
# Given a string s consisting of words and spaces, return the length of the last word in the string.

# A word is a maximal substring consisting of non-space characters only.

 

# Example 1:

# Input: 
# Output: 5
# Explanation: The last word is "World" with length 5.
s = "o"
def lengthOfLastWord(s):
    if s.count(" ") == 0:
        print(len(s))
        
    while  s.endswith(" ") :
        s=s[:-1]
    for i in range(len(s)-1,-1,-1):
            if s[i]==" " :
                print(len(s)-i-1)
lengthOfLastWord(s)                