class Solution:
    def isPalindrome(self, s: str) -> bool:

        head = 0
        tail = len(s) - 1


        while head < tail:

            while not s[head].isalpha():
                head += 1

            while not s[tail].isalpha():
                tail -= 1

            if s[head].lower() != s[tail].lower():
                return False


            head += 1
            tail -= 1
        
        return True