class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        the_map = {}

        if len(s) != len(t):
            return False

        for x in s:
            the_map[x] = the_map.get(x, 0) + 1
            #the_map.set(x) = the_map.get(x) + 1

        for y in t:
            if y not in the_map:
                return False
            if y in the_map:
                the_map[y] = the_map.get(y) - 1
                if the_map[y] == 0:
                    del the_map[y]
                #the_map.set(x) = the_map.get(x) - 1
        return not the_map
        #counts = list(the_map.values())

        
        #for i in counts:
            #if i is not 0:
                #return False
        #return True
        

