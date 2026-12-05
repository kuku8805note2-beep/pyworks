
#필수 메서드 생성 : __init__(), __str__()



class Bike:
    def __init__(self, color, gears):
        self.color = color
        self.gears = gears

    def __str__(self):
        return f"{self.color} 자전거(기어{self.gears})"

bike1 = Bike("노랑", 5);
print(bike1) #노랑 자전거(기어5)

# 자전거 3대 생성 - 

bike_list = [
    Bike("엉뚱","1"),
    Bike("검정", "2"),
    Bike("은","3")

]

for bike in bike_list:
    print(bike)