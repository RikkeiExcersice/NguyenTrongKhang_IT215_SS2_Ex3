from fastapi import FastAPI

app = FastAPI()

# Danh sách sinh viên
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# ==========================================================
# PHẦN 1: BÁO CÁO PHÂN TÍCH
# ==========================================================

# 1. Input của bài toán
#
# - Danh sách sinh viên (students).
# - Mỗi sinh viên có:
#     + id
#     + name
#     + status
#
# Ví dụ:
# {"id": 1, "name": "An", "status": "active"}

# ----------------------------------------------------------

# 2. Output mong muốn
#
# API GET /students/active trả về:
#
# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [
#         ...
#     ]
# }
#
# Trong đó data chỉ chứa những sinh viên có
# status = "active".

# ----------------------------------------------------------

# 3. Điều kiện xác định sinh viên đang học
#
# status == "active"

# ----------------------------------------------------------

# 4. Các bước xử lý API GET /students/active
#
# Bước 1:
# Nhận yêu cầu GET /students/active.
#
# Bước 2:
# Duyệt toàn bộ danh sách students.
#
# Bước 3:
# Lọc các sinh viên có status == "active".
#
# Bước 4:
# Nếu có dữ liệu:
#     Trả về message và danh sách sinh viên đang học.
#
# Nếu không có:
#     Trả về:
#
# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }

# ==========================================================
# PHẦN 2: TRIỂN KHAI API
# ==========================================================

@app.get("/students/active")
def get_active_students():

    # Lọc các sinh viên có trạng thái "active"
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    # Nếu không có sinh viên đang học
    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    # Trả về danh sách sinh viên đang học
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }
