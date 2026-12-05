# 1부터 10까지 출력
for i in range(1, 11):
    print(i)

# 1부터 10까지 짝수의 합 출력
even_sum = 0
for i in range(2, 11, 2):
    even_sum += i
    print("짝수:", i, "누적 합:", even_sum)

print("1부터 10까지 짝수의 합:", even_sum)
