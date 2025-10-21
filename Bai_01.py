# Bài 1: Xử lý ngoại lệ FileNotFoundError khi mở file không tồn tại.
# Khi file không tồn tại (chưa tạo hoặc sai đường dẫn), chương trình sẽ thông báo lỗi.

filename = 'alice.txt'

try:
    with open(filename) as f_obj:
        contents = f_obj.read()
except FileNotFoundError:
    msg = "File " + filename + " không tồn tại."
    print(msg)
