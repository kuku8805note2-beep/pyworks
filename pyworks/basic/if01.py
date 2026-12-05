# 조건문 (choice structure), if문

"""
if 조건식 :  # 조건식뒤에 콜론으로 블럭을 만듬.

    수행문 # 4칸 들여쓰기 (인덴트)
"""

# 나이에 따른 입장 여부 판전

age = 18

if age >= 15:
    print("입장가능합니다.")
else:
    print("입장불가")
#  점수에 따른 합격 여부
점수 = 75  # 점수가 60 이상이면 합격
if 점수 >= 60:
    print("합격")
else:
    print("불햡격")

# 자격증 취득(필기점수가 60이상이고, 실기점수 70이상이면 취득)

필기 = 60
실기 = 75

if 필기 >= 60 and 실기 >= 70:
    print("자격증 취득")
else:
    print("무취득")

# 다중 조건문
"""
if 조건식1 : 
    수행문1
elif 조건식2:
    수행문2
else: 
    수행문 ( 조건식 1, 2 모두 Fasle일때 ) 
"""

# 신호등

signal = "빨강"

if signal == "빨강":
    print("멈추세요")
elif signal == "노랑":
    print("주의하세요")
else:
    print("건너가세요~")

"""
num = 2


if num == 2:
    print("짝수입니다.")
else:
    print("홀수입니다.")
"""

num = 10

판단 = num % 2


if 판단 == 0:
    print("짝수입니다.")
else:
    print("홀수입니다.")
