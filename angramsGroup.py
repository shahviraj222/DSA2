class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def AnagramsCheck(word1,word2):

            if len(word1) != len(word2):
                return False

            hash = [0]*26
            for i in range(0,len(word1)):
                hash[ord(word1[i])%26]+=1
                hash[ord(word2[i])%26]-=1

            for i in range(0,26):
                if hash[i] != 0:
                    return False
            return True
            
        final_grp = []
        auxilary = [1]*len(strs)
        for i in range(0,len(strs)):
            temp_grp = [strs[i]]
            # already taken in anagrms grp
            if auxilary[i] != 1:
                continue   
            word = strs[i]
            auxilary[i] = 0
            # finding out pair for frist word 
            for j in range(i+1,len(strs)):
                if auxilary[j] != 1:
                    continue    
                result = AnagramsCheck(word,strs[j])
                if result:
                    temp_grp.append(strs[j])
                    auxilary[j] = 0

            final_grp.append(temp_grp)
            temp_grp = []        

        return final_grp        
