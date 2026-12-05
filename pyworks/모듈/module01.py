# calendar.py
import calendar

# 2026년 전체 달력을 가져와라.

# calendar.prcal(2026)

# calendar.prmonth(2026, 11)
# calendar.prmonth(2026, 11)

# calendar.prmonth(2026, 11)
# calendar.prmonth(2026, 11)
# calendar.prmonth(2026, 11)
from datetime import datetime ,date

now = datetime.now()

print(now)

today = date.today()
print("오늘", today)


#8.15
the_day = date(2026,12,15)
print(the_day)

# 날짜 차이계산

date_diff  = the_day - today

print("크리스" , date_diff)

print("d-day", date_diff.days)