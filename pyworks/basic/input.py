"""
# 입력 처리 - input(입력할 내용)
print("이름을 입력하세요")
name = input() # 사용자 입력
hospital = input()

print(name)


name = input("이름을 입력하세요: ")
print(name)


number = input ( "숫자를 입력하세요: ")
print(int(number) + 1)




## 사격형의 넓이 계산 ( 넓이 = 가로길 * 세로길이)

width = float(input ("가로입력: "))
height = float(input ("세로입력: "))

# 계산
area = width * height

print(f"넓이: {area}")



signal = input ("신호등이 색상을 입력('빨','노','파'): ")

if signal == "빨":
    print("건너요")
elif signal == "노" :
    print("주의")
elif signal == "파" :
    print("멈추")
else :
    print("선택다시")

















signal = input("선택형 문제('a','b','c'):")

if signal == "a":
    print("에이를")
elif signal == 'b':
    print("비를")
elif signal ==

"""

num = int(input("숫자를 입력하세요('1','2'): "))

홀짝 = num % 2

if 홀짝 == 0:
    print("짝수야")
else:
    print("홀수야")

print("=" * 30)
