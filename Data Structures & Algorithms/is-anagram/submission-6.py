class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mymap = dict()
        if len(s) != len(t):
            return False
        for letter in s:
            if letter not in mymap:
                mymap[letter] = 1
            else:
                mymap[letter] += 1
        for letter in t:
            if letter not in mymap:
                return False
            else:
                mymap[letter] -= 1
        for val in mymap.values():
            if val != 0:
                return False
        return True
            

        
            
        