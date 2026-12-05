# 이번 주 지출 내역을 정리하는 용돈기입장 프로그램

# 항목별 지출 금액을 딕셔너리에 저장합니다.
expenses = {
    "식비": 35000,
    "교통비": 12000,
    "카페": 9000,
    "책": 15000,
}


def calculate_total(items):
    """지출 항목들의 금액을 모두 더해 합계를 반환합니다."""
    return sum(items.values())


def print_expenses(items):
    """항목별 지출과 전체 합계를 보기 좋게 출력합니다."""
    print("이번 주 지출 내역")
    print("-" * 24)
    for name, amount in items.items():
        print(f"{name:<8}: {amount:>8,}원")
    print("-" * 24)
    print(f"{'합계':<8}: {calculate_total(items):>8,}원")


if __name__ == "__main__":
    print_expenses(expenses)
