""" 
1. input: list chứa thông tin sinh viên có các thuộc tính như id, name, status
2. output: trả về JSON có 2 đối tượng: message và data(chứa status active)
3. điều kiện xác định sinh viên đang học: active
4. các bước xử lí API GET /students/active: tiếp nhận request từ server thông qua phương thức GET bằng đường dẫn /student/active --> duyệt qua danh sách sinh viên và lọc sinh viên có status active
--> kiểm tra và in ra những sinh viên có status active
"""


from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def active_student():
    active_students = [s for s in students if s["status"] == "active"]
    if not active_student:
        return{
            "message": "Không có sinh viên đang học",
            "data": []
        }
    else:
        return{
            "message": "Danh sách sinh viên đang học",
            "data": active_students
        }