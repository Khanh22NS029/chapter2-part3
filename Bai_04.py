# Bài 4: Viết chương trình nén và giải nén tệp bằng Python.

import zipfile
import os

def nen_file(danh_sach_file, ten_zip):
    try:
        with zipfile.ZipFile(ten_zip, 'w') as zipf:
            for file in danh_sach_file:
                if os.path.exists(file):
                    zipf.write(file)
        print("Đã nén các file thành:", ten_zip)
    except Exception as e:
        print("Lỗi khi nén file:", e)

def giai_nen(ten_zip, thu_muc_dich='.'):
    try:
        with zipfile.ZipFile(ten_zip, 'r') as zipf:
            zipf.extractall(thu_muc_dich)
        print("Đã giải nén vào thư mục:", thu_muc_dich)
    except FileNotFoundError:
        print("Không tìm thấy file nén:", ten_zip)
    except Exception as e:
        print("Lỗi khi giải nén:", e)

# Ví dụ sử dụng:
# nen_file(['test1.txt', 'test2.txt'], 'my_archive.zip')
# giai_nen('my_archive.zip', './output_folder')
