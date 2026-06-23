class Solution:
    def isAnagram(self, s, t):
      return sorted(s) == sorted(t)
    
sol=Solution()
print(Solution.isAnagram(Solution,"Hello","Helol"))    




"""
Explanation:

Input: s = "anagram", t = "nagaram"

sorted(s) → ['a', 'a', 'a', 'g', 'm', 'n', 'r']

sorted(t) → ['a', 'a', 'a', 'g', 'm', 'n', 'r']


are they equal? YES!
returns True



"""