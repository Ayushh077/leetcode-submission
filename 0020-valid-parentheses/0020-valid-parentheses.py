class Solution:
    def isValid(self, s: str) -> bool:
        st = [] 
        for ch in s : 
            if ch == '(':
                st.append(')')
            elif ch == '{':
                st.append('}')
            elif ch == '[':
                st.append(']')
            else:
                if len(st) == 0 or ch != st.pop():
                     return False
        

        return len(st) == 0