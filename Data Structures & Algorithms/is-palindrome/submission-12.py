class Solution:
    def isPalindrome(self, s: str) -> bool:
        self.alphanumeric = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        l = 0
        r = len(s) -1

        while l< r:
            while  l<r and s[l] not in self.alphanumeric:
                l += 1
            while  l<r and s[r] not in self.alphanumeric:
                r -= 1
            if s[l].lower() != s[r].lower():
                    return False
                

            r -= 1
            l += 1

        return True

        
        