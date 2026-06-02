students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def check_list(student_list):
    if len(student_list) == 0:
        print('Danh sách học viên hiện đang trống.')
        return False
    return True

def validate_score(score_input):
    if score_input < 0 or score_input > 10:
        print('Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!')
        return False
    return True

def find_student_by_id(student_list, student_id):
    for std in student_list:
        if std["student_id"].upper() == student_id.strip().upper():
            return std
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    if not check_list(student_list):
        return
        
    print("-" * 75)
    print(f"{'STT':<5} | {'Mã HV':<10} | {'Họ và Tên':<20} | {'Toán':<10} | {'Anh':<10}")
    print("-" * 75)
    for i, std in enumerate(student_list, start=1):
        print(f"{i:<5} | {std['student_id']:<10} | {std['name']:<20} | {std['math_score']:<10} | {std['english_score']:<10}")
    print("-" * 75)

def add_student(student_list):
    while True:
        student_id = input('Nhập mã học viên: ').strip()
        if not student_id:
            print('Không được để trống mã học viên!')
            continue
            
        if find_student_by_id(student_list, student_id) is not None:
            print('Mã học viên đã tồn tại, vui lòng nhập mã khác!')
            continue
        break
        
    while True:
        student_name = input('Nhập tên học viên: ').strip()
        if not student_name:
            print('Không được để trống tên học viên!')
            continue
        break

    while True:
        try:
            math_score = float(input('Nhập điểm toán: '))
            if not validate_score(math_score):
                continue
            break
        except ValueError:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!')

    while True:
        try:
            english_score = float(input('Nhập điểm anh: '))
            if not validate_score(english_score):
                continue
            break
        except ValueError:
            print('Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!')

    new_student = {
        "student_id": student_id.upper(),
        "name": student_name.title(),
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print('Thêm học viên thành công!')

def update_score(student_list):
    if not check_list(student_list):
        return

    search_id = input('Nhập mã học viên cần cập nhật điểm: ').strip()
    student_found = find_student_by_id(student_list, search_id)

    if student_found is None:
        print(f'Không tìm thấy học viên mang mã {search_id}!')
    else:
        print(f'Tìm thấy học viên: {student_found["name"]} (Mã hiện tại: {student_found["student_id"]})')
        
        while True:
            try:
                math_score = float(input('Nhập điểm toán mới: '))
                if not validate_score(math_score):
                    continue
                break
            except ValueError:
                print('Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!')

        while True:
            try:
                english_score = float(input('Nhập điểm anh mới: '))
                if not validate_score(english_score):
                    continue
                break
            except ValueError:
                print('Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!')

        student_found["math_score"] = math_score
        student_found["english_score"] = english_score
        print('Cập nhật điểm thi thành công!')

def evaluate_students(student_list):
    if not check_list(student_list):
        return

    print("\n===== KẾT QUẢ ĐÁNH GIÁ HỌC LỰC =====")
    print("-" * 65)
    for std in student_list:
        avg_score = (std["math_score"] + std["english_score"]) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {std['student_id']:<6} | Tên: {std['name']:<20} | ĐTB: {avg_score:<5.2f} | Xếp loại: {rank}")
    print("-" * 65)

while True:
    print("""\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình""")
    
    choice = input('Nhập lựa chọn của bạn (1-5): ').strip()
    print()

    if choice not in ["1", "2", "3", "4", "5"]:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
    elif choice == "1":
        display_students(students) 
    elif choice == "2":
        add_student(students)      
    elif choice == "3":
        update_score(students)     
    elif choice == "4":
        evaluate_students(students) 
    elif choice == "5":
        print('Cảm ơn bạn đã sử dụng hệ thống!')
        break

"""
1. Phân tích Input/Output cho từng hàmcheck_list:
 Nhận list học viên $\rightarrow$ Trả về bool (True nếu có dữ liệu, False nếu trống).validate_score: 
 Nhận float (điểm) $\rightarrow$ Trả về bool (True nếu từ 0-10, False nếu sai phạm vi).find_student_by_id: 
 Nhận list học viên và str (mã tìm) $\rightarrow$ Trả về dict học viên (nếu thấy) hoặc None.get_rank: 
 Nhận float (điểm trung bình) $\rightarrow$ Trả về str (Xếp loại: Giỏi, Khá, Trung bình, Yếu).display_students: 
 Nhận list học viên $\rightarrow$ Không trả về giá trị (chỉ in danh sách dạng bảng).add_student: 
 Nhận list học viên $\rightarrow$ Không trả về giá trị (chỉ thêm học viên mới vào danh sách gốc).update_score: 
 Nhận list học viên $\rightarrow$ Không trả về giá trị (chỉ ghi đè điểm mới cho học viên được chọn).evaluate_students: Nhận list học viên $\rightarrow$ Không trả về giá trị (chỉ tính điểm trung bình và in xếp loại).
2. Đề xuất giải pháp (Lý do chia nhỏ hàm)
Chia nhỏ hàm giúp tái sử dụng mã nguồn (như dùng chung hàm check điểm cho cả thêm và sửa), dễ khoanh vùng sửa lỗi và giữ cho cấu trúc code luôn tường minh, dễ đọc.
 """