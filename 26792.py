T = int(input())
for test_case in range(T):
    X, Y = map(int, input().split())
    A = int((X+Y)/2)
    B = int((X-Y)/2)
    print(A, B)