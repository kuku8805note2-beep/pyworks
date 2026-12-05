while True:
    text = input("숫자를 입력하세요: ")

    try:
        number = int(text)
    except ValueError:
        print("문자가 아닌 숫자를 입력하세요.")
        continue

    if number % 2 == 0:
        print("짝수입니다.")
    else:
        print("홀수입니다.")

    if number >= 10:
        print("10 이상입니다.")
    break
