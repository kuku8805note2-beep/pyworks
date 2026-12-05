# 연산자 - 대입, 산술, 비교 연산자
# 산술 연산자

a = 7
b = 2
"""
print(a + b, a - b, a * b, a / b)
print(a // b)  # 3(몫)
print(a % b)  # 1(나머지))
print(f"몫을 구해요", a % b)

print(a**b)

"""

count = 10

count = count + 1
print("count =", count)
# print(f"count ="count)

# 현재 카우트 1을 10을 곱하시요

count = 10
count = count * 10
# print (f{"현재 카운트"}{count)
# print (f{"현재 카운트"}{count})

count = 10
count += 1
print("count=", count)

count = 10
count *= 10
count = count * 10
print("count = ", count)

bread = 30
human = 4

print("한사람 몫", bread // human)
print("한사람 나머지", bread % human)
print(f"한사람 나머지{bread % human}")

print(f"연산자{bread*human}")


# 비교 연산자  - > , >= , <, <=

x = 3
y = -2

print(x > y)  # True
print(x < y)
print(x <= y)
print(x != y)  # true


# 논리연산자 - 비교 구문이 2개 이상일때
"""
and - 2개의 조건이 모두 참일때 

or - 2개의 조건중 하나만 참이어도 참 
not - 조건의 반대 ( not true -> False)

"""
x = 3
y = -2

result1 = (x > y) and (y < 0)  # True
print("결과값", result1)
print(f"결과값{result1}")
# print(f"결과값"{result1})

result2 = (x > y) or (y > 0)
print(f"결과값{result2}")


# 문자 더하기

str1 = "안녕"
str2 = "하세요"
print(str1 + str2)

fruit = "감"
count = 4
print(fruit + "의 개수" + str(count))


# str() - 숫자형을 문자형으로 변환하는 함수
print(fruit + "의 개수" + str(count))
print(fruit + f"의 개수" + str(count))
print(f"{fruit} 의 개수{count}")
print(f"{fruit} 의 개수{count}")
