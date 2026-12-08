class Solution:
    def isPalindrome(self, x: int) -> bool:
        z=x
        y=0
        while x>0:
            l_d=x%10
            y=(y*10)+l_d
            x=x//10
        if z==y:
            return True
        else:
            return False

        