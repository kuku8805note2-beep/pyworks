
#객체 지향 언어으 꽃 - 클래스다

#클래스 - 데이터(속서) + 동작 (기능) 으로 구성 
class Car: 
    #생성자
    def __init__(self, color, model):
        self.color = color
        self.model = model
    #메서드(self는 문법으로 필수로 붙임)
    def drive(self):
        print(f"{self.color} {self.model} 자동차가 달린다.")


#객체(object) 생성

# car1 = Car("흰색", "아빤데")

# print(car1)
# car1.drive()

# car2 = Car("검정","소나타")
# car2.drive()

# 객체 리스트 

car_list = [
    Car("흰색","av"),
    Car("검정","so"),
    Car("은색","ev6")
]

for car in car_list:
    car.drive()

print("총 차량수" , len(car_list))
