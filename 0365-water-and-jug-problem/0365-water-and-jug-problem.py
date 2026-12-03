from collections import deque
from math import gcd
class Solution:
    def canMeasureWater(self, A: int, B: int, target: int) -> bool:
        if target==0:
            return True
        if target>(A+B):
            return False
        if target%gcd(A,B)!=0:
            return False
        q=deque([(0,0,0)])
        v=set()
        v.add((0,0)) 
        while q:
            x,y,s=q.popleft()
            if x==target or y==target or x+y==target:
                return True  
            for (nx,ny) in [(A,y),(x,B),(0,y),(x,0),(x-min(x,B-y),y+min(x,B-y)),(x+min(y,A-x),y-min(y,A-x))]:
                if (nx,ny) not in v:
                    v.add((nx,ny)) 
                    q.append((nx,ny,s+1))
        return False 
            