'''
1. Thiết kế module

Tên module: data/students.py
Vai trò: Lưu trữ dữ liệu sinh viên ban đầu.
Các hàm chính: Không có.
Kiểu import sử dụng:
- import data.students as students_data


Tên module: utils/score_utils.py
Vai trò: Xử lý tính điểm trung bình và phân loại học lực.
Các hàm chính:
- calculate_average(scores)
- classify_student(average)

Kiểu import sử dụng:
- from utils.score_utils import calculate_average
- import utils.score_utils as score_utils


Tên module: utils/string_utils.py
Vai trò: Chuẩn hóa tên sinh viên.
Các hàm chính:
- normalize_student_names(records)

Kiểu import sử dụng:
- import utils.string_utils


Tên module: utils/random_utils.py
Vai trò: Sinh mã bài tập ngẫu nhiên.
Các hàm chính:
- generate_assignment_code()

Kiểu import sử dụng:
- import random
- import string


Tên module: reports/report_generator.py
Vai trò: Hiển thị điểm sinh viên và xuất báo cáo học tập.
Các hàm chính:
- display_student_scores(records)
- export_learning_report(records)

Kiểu import sử dụng:
- from utils.score_utils import calculate_average
- from datetime import datetime
- from colorama import Fore, Style


Tên module: main.py
Vai trò: Điều khiển menu chương trình.
Các hàm chính:
- main()

Kiểu import sử dụng:
- import data.students as students_data
- from reports.report_generator import display_student_scores
- from reports.report_generator import export_learning_report
- from utils.string_utils import normalize_student_names
- from utils.random_utils import generate_assignment_code


2. Phân tích hàm

Tên hàm:
calculate_average(scores)

Input:
scores (list)

Output:
float

Module chứa hàm:
utils/score_utils.py

Mô tả luồng xử lý/Pseudocode:

1. Kiểm tra danh sách rỗng.
2. Duyệt từng phần tử.
3. Chỉ lấy các giá trị int hoặc float.
4. Tính tổng và đếm số lượng hợp lệ.
5. Nếu không có điểm hợp lệ trả về 0.
6. Trả về điểm trung bình.


Tên hàm:
classify_student(average)

Input:
average (float)

Output:
str

Module chứa hàm:
utils/score_utils.py

Mô tả luồng xử lý/Pseudocode:

1. Nếu average >= 8 trả về "Giỏi".
2. Nếu average >= 6.5 trả về "Khá".
3. Nếu average >= 5 trả về "Trung bình".
4. Ngược lại trả về "Yếu".


Tên hàm:
display_student_scores(records)

Input:
records (list)

Output:
None

Module chứa hàm:
reports/report_generator.py

Mô tả luồng xử lý/Pseudocode:

1. Kiểm tra danh sách rỗng.
2. Hiển thị tiêu đề.
3. Duyệt từng sinh viên.
4. Tính điểm trung bình.
5. Phân loại học lực.
6. In thông tin ra màn hình.


Tên hàm:
normalize_student_names(records)

Input:
records (list)

Output:
None

Module chứa hàm:
utils/string_utils.py

Mô tả luồng xử lý/Pseudocode:

1. Kiểm tra danh sách rỗng.
2. Duyệt từng sinh viên.
3. Xóa khoảng trắng đầu cuối.
4. Tách chuỗi thành các từ.
5. Ghép lại bằng 1 khoảng trắng.
6. Viết hoa chữ cái đầu mỗi từ.
7. Cập nhật dữ liệu.
8. Hiển thị kết quả.


Tên hàm:
generate_assignment_code()

Input:
Không có

Output:
str

Module chứa hàm:
utils/random_utils.py

Mô tả luồng xử lý/Pseudocode:

1. Tạo tập ký tự gồm chữ hoa và số.
2. Sinh ngẫu nhiên 4 ký tự.
3. Ghép tiền tố "PY-".
4. Trả về mã bài tập.


Tên hàm:
export_learning_report(records)

Input:
records (list)

Output:
None

Module chứa hàm:
reports/report_generator.py

Mô tả luồng xử lý/Pseudocode:

1. Kiểm tra dữ liệu rỗng.
2. Đếm tổng sinh viên.
3. Tính ĐTB từng sinh viên.
4. Đếm số đạt yêu cầu.
5. Đếm số cần cải thiện.
6. Lấy thời gian hiện tại.
7. Ghi báo cáo vào file txt.
8. Hiển thị thông báo thành công bằng colorama.


Tên hàm:
main()

Input:
Không có

Output:
None

Module chứa hàm:
main.py

Mô tả luồng xử lý/Pseudocode:

1. Hiển thị menu.
2. Nhập lựa chọn.
3. Dùng match-case xử lý.
4. Gọi chức năng tương ứng.
5. Kiểm tra dữ liệu nhập.
6. Lặp lại bằng while True.
7. Thoát khi chọn 5.


2. Triển khai code
-->
rikkei_learning_tools/
├── main.py
├── data/
│   └── students.py
├── utils/
│   ├── __init__.py
│   ├── score_utils.py
│   ├── string_utils.py
│   └── random_utils.py
└── reports/
    ├── __init__.py
    └── report_generator.py
'''

import data.students as students_data

from reports.report_generator import display_student_scores
from reports.report_generator import export_learning_report

from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code


def main():
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát chương trình")
        print("====================================================")

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_student_scores(
                    students_data.student_records
                )

            case "2":
                normalize_student_names(
                    students_data.student_records
                )

            case "3":
                print("\n--- SINH MÃ BÀI TẬP ---")
                print(
                    f"Mã bài tập của bạn là: "
                    f"{generate_assignment_code()}"
                )

            case "4":
                export_learning_report(
                    students_data.student_records
                )

            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break

            case _:
                print(
                    "Chức năng không hợp lệ. "
                    "Vui lòng chọn từ 1 đến 5."
                )


if __name__ == "__main__":
    main()