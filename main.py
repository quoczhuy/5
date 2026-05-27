while True:

    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem thống kê")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))
    if choice == 1:

        branch_count = int(input("Nhập số lượng chi nhánh: "))

        max_students = 0
        best_branch = 0

        for branch in range(1, branch_count + 1):

            print(f"\nChi nhánh {branch}")

            class_count = int(
                input("Nhập số lớp học: ")
            )

            total_students = 0
            has_low_class = False

            for classroom in range(1, class_count + 1):

                while True:

                    student_count = int(
                        input(
                            f"Nhập số học viên lớp {classroom}: "
                        )
                    )

                    if student_count < 0:
                        print(
                            "Số học viên không hợp lệ. Nhập lại."
                        )
                        continue

                    break

                total_students += student_count

                if student_count < 10:
                    has_low_class = True

                    print(
                        f"Lớp {classroom} có sĩ số dưới 10 học viên"
                    )

            print(
                f"Tổng học viên chi nhánh {branch}: "
                f"{total_students}"
            )

            if not has_low_class:
                print(
                    "Không có lớp nào dưới 10 học viên"
                )

            if total_students > max_students:
                max_students = total_students
                best_branch = branch

        print(
            f"\nChi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {best_branch}"
        )

    elif choice == 2:

        print("\n===== HƯỚNG DẪN =====")
        print("1. Nhập số lượng chi nhánh")
        print("2. Nhập số lớp của từng chi nhánh")
        print("3. Nhập số học viên từng lớp")
        print("4. Hệ thống sẽ thống kê tự động")

    elif choice == 3:

        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")