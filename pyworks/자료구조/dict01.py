# 딕셔너리 : 키- 값으로 쌍으로 데이터를 저장

student = {"name": "한국인", "graude": 3}

print(student)
print(student.keys())
print(student.values())
print(f"전체 출력이다 items를 써서 : {student.items()}")

print(type(student))

# 학생의 이름 검색
# 검색은 키로 하고 []로 해라.

name = student["name"]
print(name)
print(student["graude"])

student["city"] = "서울"

print(student)

# 요소 삭제

del student["graude"]

print(student)
# for 문 출력

for so in student:
    print(so, student[so])


for key in student:
    print(key, student[key])


