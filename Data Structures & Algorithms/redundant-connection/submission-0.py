class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = list(range(len(edges) + 1))

        def findparent(x):
            while x is not parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
    
        for a, b in edges:
            pa, pb = findparent(a), findparent(b)
            if pa == pb:
                return [a, b]
            parent[pa] = pb


        
