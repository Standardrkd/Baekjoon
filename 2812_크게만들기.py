N, K = map(int, input().split())
A = list(map(int, list(input())))
rm_cnt = 0

rm_cnt += A.index(max(A[:K]))
A = A[A.index(max(A[:K])):]

print(A, rm_cnt)