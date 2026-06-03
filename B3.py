raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print(raw_data)
    elif choice == "2":
        print("\n{:<10}{:<20}{:<18}{:<10}".format(
            "ID", "HỌ TÊN", "SĐT", "PHÒNG BAN"
        ))
        employees = raw_data.split("|")
        for employee in employees:
            fields = employee.split(";")

            emp_id = fields[0].strip().upper()
            name = fields[1].strip().title()
            phone = fields[2].strip()
            phone = phone.replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            department = fields[3].strip().upper()

            print("{:<10}{:<20}{:<18}{:<10}".format(
                emp_id, name, phone, department
            ))
    elif choice == "3":
        search_id = input("Nhập mã nhân viên: ").strip().upper()

        found = False
        employees = raw_data.split("|")
        for employee in employees:
            fields = employee.split(";")
            emp_id = fields[0].strip().upper()
            if emp_id == search_id:
                name = fields[1].strip().title()

                phone = fields[2].strip()
                phone = phone.replace("-", "")
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                department = fields[3].strip().upper()
                print("\nID:", emp_id)
                print("Họ tên:", name)
                print("SĐT:", phone)
                print("Phòng ban:", department)

                found = True
                break

        if found == False:
            print("Không tìm thấy nhân viên")
    elif choice == "4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")