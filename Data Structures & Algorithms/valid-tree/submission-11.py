class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        seen = set()

        def dfs(i, prev=None):
            if i in seen:
                return False

            seen.add(i)
            
            for nei in adj[i]:
                if nei == prev:
                    continue
                
                if not dfs(nei, i):
                    return False

            return True
        
        if not dfs(0):
            return False

        return len(seen) == n

        