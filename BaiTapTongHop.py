while True:
    employee_count = int(input("Nhập số lượng nhân viên: "))

    for i in range(1, employee_count + 1):
        print(f"\nNhân viên {i}")

        employee_name = input("Tên nhân viên: ")
        working_days = int(input("Số ngày đi làm: "))

        print("Thông tin nhân viên:")
        print(f"Tên: {employee_name}")
        print(f"Số ngày đi làm: {working_days}")

        if working_days >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")

    continue_program = input("\nTiếp tục chương trình? (y/n): ")

    if continue_program == "n":
        print("Chương trình kết thúc")
        break
