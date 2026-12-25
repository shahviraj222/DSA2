class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        for num in nums:
            if num in hash:
                hash[num]+=1

            else:
                hash[num] = 1  

        
        # diction to list converstion
        f = list(hash.items())

        # bubble sort
        for i in range(len(f)):
            for j in range(len(f)-i-1):
                if f[j][1]>f[j+1][1]:
                    f[j],f[j+1] = f[j+1],f[j]

        # reverse the array
        f = f[::-1] 
        temp = []
        for i in range(0,k):
            temp.append(f[i][0])

        return temp


