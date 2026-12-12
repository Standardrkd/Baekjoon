a, b = map(int, input().split())
time = 0 if a >= 0 else 86400
cnt = 0
for i in range(1, 86401):
    time += a/b
    if (time%43200) == i%43200:
        cnt += 1
        print(time//3600, (time%3600)//60, (time%3600)%60)
print(cnt)