class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_str_len = min([len(string) for string in strs])

        for str_idx in range(min_str_len):
            char = strs[0][str_idx]
            if all([word[str_idx] == char for word in strs]): 
                continue
            else:
                return strs[0][:str_idx]
        
        return strs[0][:min_str_len]
                


            
        