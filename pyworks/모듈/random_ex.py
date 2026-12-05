# 랜덤 모듈 임포트 ( random.py)
# random(), randint() , choice()

import random

# 0.0 <= 랜던값(실수) <1.0
# print(random.random())

# 시드 설정 - 한 번 무작위로 설정
# random.seed(11)
# print(random.random())

# print(random.randint(1,10))

coin = random.randint(0, 1)
print(coin)

if coin == 0:
    print("앞면")
else:
    print("뒷면")

fruits = ["apple", "banan", "pea"]

print(random.choice(fruits))

coin = random.choice(["앞면", "뒷면"])

print(coin)
