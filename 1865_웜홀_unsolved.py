tc = int(input())

for _ in range(tc):
    N, M, W = map(int, input().split())
    graph = [[] for i in range(N+1)]
    for i in range(M):
        s, e, t = map(int, input().split())
        graph[s].append((e. t))
        graph[e].append((s, t))
    for i in range(W):
        s, e, t = map(int, input().split())
        graph[s].append((e -t))
        

        

