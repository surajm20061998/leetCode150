# Need to look at this again, understood basic idea of union find implementation but need to look at it again
# Union Find Solution

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        N = len(edges)
        par = [i for i in range(N+1)]
        rank = [1] * (N+1)

        def find(n):
            if n!=par[n]:
                par[n] = find(par[n])
            return par[n]

        def union(n1,n2):
            p1, p2 = find(n1), find(n2)
            if p1==p2:
                return False
            if rank[p1]>rank[p2]:
                par[p2] = p1
                rank[p1]+=rank[p2]
            else:
                par[p1] = p2
                rank[p2]+=rank[p1]
            return True

        for n1, n2 in edges:
            if not union(n1,n2):
                return [n1,n2]


# Came across this question again
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        N = len(edges)
        parent = [i for i in range(N+1)]
        rank = [1]*(N+1)

        def find(x):
            if parent[x]!=x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x,y):
            parentX, parentY = find(x), find(y)
            if parentX == parentY:
                return False

            if rank[parentX] < rank[parentY]:
                parent[parentX] = parentY
                rank[parentY] += rank[parentX]
            else:
                parent[parentY] = parentX
                rank[parentX] += rank[parentY]
            return True

        for u,v in edges:
            if not union(u,v):
                return [u,v]      
        