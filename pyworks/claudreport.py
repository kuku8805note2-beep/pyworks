"""직원명단.xlsx를 부서별 요약과 직원 목록이 담긴 엑셀(.xlsx) 파일로 변환합니다."""

from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

# report.py와 같은 폴더 아래 datas 폴더에서 원본 파일을 찾습니다.
INPUT_FILE = Path(__file__).parent / "datas" / "직원명단.xlsx"
OUTPUT_FILE = Path(__file__).parent / "직원현황_보고서.xlsx"


def read_employee_rows(file_path):
    """첫 번째 시트에서 행을 읽어 (머리글 목록, 직원 딕셔너리 목록)을 돌려줍니다."""
    wb = load_workbook(file_path, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        raise ValueError("엑셀 파일에 읽을 데이터가 없습니다.")

    headers = [str(h) if h is not None else "" for h in rows[0]]
    employees = []
    for row in rows[1:]:
        employee = dict(zip(headers, row))
        if employee.get("이름"):
            salary = employee.get("월급") or 0
            employee["월급"] = int(float(str(salary).replace(",", "")))
            employees.append(employee)

    required = {"이름", "부서", "월급"}
    if not employees or not required.issubset(headers):
        raise ValueError("첫 시트에 이름, 부서, 월급 열이 필요합니다.")
    return headers, employees


def add_sheet(wb, name, rows):
    """새 시트를 만들고 행을 채웁니다. 첫 행은 굵게 표시합니다."""
    # 시트 이름은 31자 이하, 일부 특수문자 금지
    safe_name = "".join(c for c in str(name) if c not in '[]:*?/\\')[:31] or "시트"
    ws = wb.create_sheet(safe_name)
    for row in rows:
        ws.append(row)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    return ws


def main():
    headers, employees = read_employee_rows(INPUT_FILE)

    by_department = {}
    for employee in employees:
        department = employee.get("부서") or "미분류"
        by_department.setdefault(department, []).append(employee)

    wb = Workbook()
    wb.remove(wb.active)  # 기본으로 생기는 빈 시트 삭제

    # 요약 시트: 숫자는 숫자 그대로 넣어서 엑셀에서 계산할 수 있습니다.
    summary_rows = [["부서", "인원", "월급 합계", "월급 평균"]]
    for department in sorted(by_department):
        people = by_department[department]
        total_salary = sum(p["월급"] for p in people)
        summary_rows.append([department, len(people), total_salary,
                             round(total_salary / len(people))])
    add_sheet(wb, "요약", summary_rows)

    # 부서별 직원 목록 시트
    for department in sorted(by_department):
        detail_rows = [headers]
        for employee in by_department[department]:
            detail_rows.append([employee.get(h, "") for h in headers])
        add_sheet(wb, department, detail_rows)

    wb.save(OUTPUT_FILE)
    print(f"보고서를 저장했습니다: {OUTPUT_FILE}")
    print(f"직원 {len(employees)}명, 부서 {len(by_department)}개")


if __name__ == "__main__":
    main()