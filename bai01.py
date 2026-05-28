total_budget = 0
for employee in range(1,4):
    print(f"đang xử lý nhân viên số {employee}")
    salary = int(input("Nhập lương của nhân viên "))
    # thực hiện cộng dồn vào chiêc hộp
    total_budget += salary
print(f"Tổng ngân sách lương cho 3 nhân viên là {total_budget}")
#     Vì sao bị lỗi chỉ giữ giá trị cuối:
# Do đặt total_budget = 0 bên trong vòng lặp
# Mỗi lần lặp bị reset về 0 → mất dữ liệu trước
# Lỗi logic kinh điển:
# Khai báo biến tích lũy sai vị trí (scope)
# Quy tắc:
# Biến cộng dồn phải đặt ngoài vòng lặp