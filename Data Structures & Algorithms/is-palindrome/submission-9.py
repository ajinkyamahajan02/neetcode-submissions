class Solution:
    def isPalindrome(self, s: str) -> bool:

        head = 0
        tail = len(s) - 1


        while head < tail:

            if not s[head].isalpha():
                head += 1

            if not s[tail].isalpha():
                tail -= 1

            if s[head].lower() == s[tail].lower():
                head += 1
                tail -= 1

            else:
                return False

        return True 