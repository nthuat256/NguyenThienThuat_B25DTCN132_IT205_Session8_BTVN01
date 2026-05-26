# input: tên tài khoản, tiêu đề video, mô tả video và hashtag. str
# Output gồm: dữ liệu sau khi chuẩn hóa, thống kê độ dài mô tả, số lượng từ, số lượng hashtag và kết quả tìm kiếm/thay thế từ khóa.
# Sử dụng while True để tạo menu chạy liên tục và match-case để xử lý từng chức năng.
# Các phương thức xử lý chuỗi chính: strip(), title(), lower(), upper(), split(), join(), replace(), count().
# Kiểm tra dữ liệu menu bằng isdigit() để tránh nhập sai kiểu dữ liệu.
# Kiểm tra tên tài khoản và mô tả không được rỗng bằng strip() == "".
# Kiểm tra hashtag hợp lệ bằng các điều kiện: bắt đầu bằng #, không chứa khoảng trắng, đủ độ dài và không chứa ký tự đặc biệt.
# Sau khi xử lý xong, chương trình quay lại menu cho tới khi người dùng chọn chức năng thoát
hashtags = []
description = ""
username = ""

while True:
    print("+==================================================+")
    print("|         HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK         |")
    print("+==================================================+")
    print("|   1. Nhập và phân tích thông tin video           |")
    print("|   2. Chuẩn hóa tên tài khoản                     |")
    print("|   3. Kiểm tra tính hợp lệ của hashtag            |")
    print("|   4. Tìm kiếm và thay thế từ khóa trong mô tả    |")
    print("|   5. Thoát chương trình                          |")
    print("+==================================================+")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match int(choice):
        case 1:
            username = input("Nhập tên tài khoản: ").strip()

            if username == "":
                print("Tên tài khoản không được rỗng")
                continue

            title = input("Nhập tiêu đề video: ").strip().title()

            description = input("Nhập mô tả video: ").strip()

            if description == "":
                print("Mô tả video không được rỗng")
                continue

            hashtag_input = input("Nhập hashtag (cách nhau dấu phẩy): ")

            hashtags = []
            for tag in hashtag_input.split(","):
                tag = tag.strip()
                if tag != "":
                    hashtags.append(tag)

            print("\n===== THỐNG KÊ VIDEO =====")
            print("Tên tài khoản:", username)
            print("Tiêu đề video:", title)
            print("Mô tả video:", description)
            print("Độ dài mô tả:", len(description))
            print("Số lượng từ:", len(description.split()))
            print("Danh sách hashtag:", ", ".join(hashtags))
            print("Số lượng hashtag:", len(hashtags))
            print("Mô tả chữ thường:", description.lower())
            print("Mô tả chữ hoa:", description.upper())

        case 2:
            if username == "":
                username = input("Nhập tên tài khoản: ")

            old_username = username
            new_username = "@" + username.strip().lower()

            print("Tên ban đầu:", old_username)
            print("Tên chuẩn hóa:", new_username)

        case 3:
            tag = input("Nhập hashtag: ").strip()

            if tag == "":
                print("Hashtag không được rỗng")

            elif not tag.startswith("#"):
                print("Hashtag phải bắt đầu bằng #")

            elif " " in tag:
                print("Hashtag không được chứa khoảng trắng")

            elif len(tag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            elif not tag[1:].replace("_", "").isalnum():
                print("Hashtag chỉ chứa chữ, số hoặc dấu gạch dưới")

            else:
                hashtags.append(tag)
                print("Hashtag hợp lệ")
                print("Danh sách hashtag:", ", ".join(hashtags))

        case 4:
            if description == "":
                print("Chưa có mô tả video")
                continue

            old_word = input("Nhập từ khóa cần tìm: ")
            new_word = input("Nhập từ khóa thay thế: ")

            count = description.count(old_word)

            if count > 0:
                description = description.replace(old_word, new_word)

                print("Mô tả sau thay thế:")
                print(description)
                print("Số lần xuất hiện:", count)

            else:
                print("Không tìm thấy từ khóa")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")