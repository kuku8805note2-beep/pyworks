

class Cart:
    #생성자
    def __init__(self):
        self.items = []

    #아이템 추가

    def add_item(self, item):
        self.items.append(item)

    #아이템 목록 조회(출력)
    
    def get_items(self):
        print("장바구니: ", self.items)

    def item_count(self):
        return len(self.items)


# 객체 생성

my_cart = Cart()
my_cart.add_item("라면")
my_cart.add_item("커피")
my_cart.get_items()

print("아이템 개수" ,my_cart.item_count())