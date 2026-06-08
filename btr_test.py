students_list = [
    {
    "id_student": "SV01",
    "full_name": "Dieu Bao Thai Khang",
    "math_score": 8.0,
    "physics_score": 7.0,
    "chemistry_score": 6.0,
    "average_score": 7.0,
    "classification": "Kha"
    },
    {
    "id_student": "SV02",
    "full_name": "Tran Thi B",
    "math_score": 8.0,
    "physics_score": 9.0,
    "chemistry_score": 9.0,
    "average_score": 8.7,
    "classification": "Gioi"
    }
]
def menu():
    print("""\n\nMenu
1. Hien thi danh sach sinh vien
2. Tiep nhan sinh vien
3. Cap nhat ket qua hoc tap
4. Xoa sinh vien
5. Tiem kiem sinh vien
6. Thong ke diem trung binh
7. Phan loai hoc luc
8. Thoat""")
    
def find_index(list_id_student, input_id):
    for index, id in enumerate(list_id_student):
        if id.get("id_student") == input_id:
            return index
    return -1

def dtb(diem_toan, diem_ly, diem_hoa):
    average_score = (float(diem_toan) + float(diem_ly) + float(diem_hoa)) / 3
    return average_score

def ktr_score(check_score):
    if not check_score.isdigit():
        return False
    check_score = int(check_score)
    if check_score > 10.0 or check_score < 0:
        return False
    return True

def xlhl(xl):
    if xl < 5.0 and xl >= 0:
        return "Yeu"
    elif xl >= 5.0 and xl < 7.0:
        return "Trung binh"
    elif xl >= 7.0 and xl < 8.0:
        return "Kha"
    elif xl >= 8.0 and xl <= 10.0:
        return "Gioi"
    else:
        return "Xep loai khong hop le"
    
def add_student(student_list):
    add_id_student = input("Nhap ma sinh vien can them: ")
    if find_index(student_list, add_id_student) != -1:
        print("Ma sinh vien da ton tai")
        return
    add_full_name_student = input("Nhap ten sinh vien can them: ")
    if add_full_name_student == "":
        print("Ten sinh vien khong duoc de trong")
        return
    add_math_score_student = input("Nhap diem toan sinh vien can them: ")
    if ktr_score(add_math_score_student) == False:
        print("Diem toan khong hop le")
        return
    add_physics_score_student = input("Nhap diem ly sinh vien can them: ")
    if ktr_score(add_physics_score_student) == False:
        print("Diem ly khong hop le")
        return
    add_chemistry_score_student = input("Nhap diem hoa sinh vien can them: ")
    if ktr_score(add_chemistry_score_student) == False:
        print("Diem hoa khong hop le")
        return
    average_score = dtb(add_math_score_student, add_physics_score_student, add_chemistry_score_student)
    academic_ranking = xlhl(average_score)
    student_list.append({
        "id_student": add_id_student,
        "full_name": add_full_name_student,
        "math_score": float(add_math_score_student),
        "physics_score": float(add_physics_score_student),
        "chemistry_score": float(add_chemistry_score_student),
        "average_score": float(average_score),
        "classification": academic_ranking
    })
    print("Them sinh vien thanh cong")

def ht_list_student(students):
    if students == []:
        print("Danh sach sien vien hien dang trong")
        return
    print(f'{"MSV":<5} | {"Ten sinh vien":<25} | {"Diem toan":<10} | {"Diem ly":<10} | {"Diem hoa":<10} | {"Diem tb":<10} | {"Xep loai"}')
    for student in students:
        print(f'{student.get("id_student"):<5} | {student.get("full_name"):<25} | {student.get("math_score"):<10} | {student.get("physics_score"):<10} | {student.get("chemistry_score"):<10} | {student.get("average_score"):<10} | {student.get("classification")}')

def update_student(update_students):
    update_student_id = input("Nhap ma id can cap nhat: ")
    if find_index(update_students, update_student_id) == -1:
        print("Khong tim thay ma sinh vien can cap nhat")
        return
    index = find_index(update_students,update_student_id)
    update_math_score_student = input("Nhap diem toan sinh vien can cap nhat: ")
    if ktr_score(update_math_score_student) == False:
        print("Diem toan khong hop le")
        return
    update_physics_score_student = input("Nhap diem ly sinh vien can cap nhat: ")
    if ktr_score(update_physics_score_student) == False:
        print("Diem ly khong hop le")
        return
    update_chemistry_score_student = input("Nhap diem hoa sinh vien can cap nhat: ")
    if ktr_score(update_chemistry_score_student) == False:
        print("Diem hoa khong hop le")
        return
    average_score = dtb(update_math_score_student, update_physics_score_student, update_chemistry_score_student)
    academic_ranking = xlhl(average_score)
    update_students[index]["math_score"] = float(update_math_score_student)
    update_students[index]["physics_score"] = float(update_physics_score_student)
    update_students[index]["chemistry_score"] = float(update_chemistry_score_student)
    update_students[index]["average_score"] = float(average_score)
    update_students[index]["classification"] = academic_ranking
    print("Da cap nhat sinh vien")

def main():
    while True:
        menu()
        choice = input("Nhap lua chon chuc nang: ")
        if not choice.isdigit():
            print("Lua chon khong hop le")
        choice = int(choice)
        match choice:
            case 1:
                ht_list_student(students_list)
            case 2:
                add_student(students_list)
            case 3:
                update_student(students_list)
            case 8:
                print("Thoat chuong trinh")
                break
            case _:
                print("Lua chon khong hop le, vui long chon lai")

main()