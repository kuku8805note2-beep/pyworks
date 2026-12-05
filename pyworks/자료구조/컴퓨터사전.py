dic = {
    "변수": " 데이터를 저장하는 이름이 있는 메모리 공간",
    "cpu": "컴퓨터 중앙처리 ",
    "함수": "특정 작업을 수행하는 코드",
    "ram": "주기억 메모리",
}


while True:

    word = input("\n 검색 단어입력해")

    key = word.upper()

    if key in dic:
        print(dic[key])
    else:
        print("사전없어. ")

    confirm = input("계속(y/n)")
    if confirm != "y":
        break
