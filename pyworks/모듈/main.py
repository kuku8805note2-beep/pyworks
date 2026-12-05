from mod import add, sub, mul, div

value1 = add(10, 0)
print("더해", value1)

value2 = sub(20, 0)
value3 = mul(20, 0)
print("빼라", value2)
print("빼라", value2)
print("빼라", value2)
print(f"곱해라{value3}")

# 나눗셈은 0으로 나누면 오류가 나므로 예외를 처리합니다.
try:
except ZeroDivisionError:
    value4 = div(20, 0)
    print("나눗셈 오류: 0으로 나눌 수 없습니다.")
else:
    print(f"나눠라{value4}")

print(dir(add))
