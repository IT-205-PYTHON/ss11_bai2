# (1) Phân tích lỗi

# Dictionary employee gồm những key nào?
# -> employee_id, full_name, department, status

# Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# -> Dictionary truy cập bằng key, không truy cập bằng index

# Dictionary có truy cập phần tử bằng index giống list không?
# -> Không

# Muốn lấy mã nhân viên "NV001", cần viết:
# employee["employee_id"]

# Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
# -> Dictionary không có key "name"

# Key đúng để lấy họ tên nhân viên là gì?
# -> "full_name"

# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
# -> Tạo key mới "employee_status" thay vì cập nhật key "status"

# Muốn cập nhật trạng thái nhân viên cần dùng key nào?
# -> "status"

# Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
# -> Dictionary không có phương thức append()

# Dictionary có phương thức append() không?
# -> Không

# Muốn thêm lương cơ bản cần viết:
# employee["base_salary"] = 15000000

# Vì sao dòng sau gây lỗi?
# del employee["team"]
# -> Dictionary không có key "team"

# Muốn xóa thông tin phòng ban cần dùng key nào?
# -> "department"


# code sửa

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)