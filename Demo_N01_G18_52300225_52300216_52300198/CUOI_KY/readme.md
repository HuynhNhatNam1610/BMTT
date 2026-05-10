Cách tải John the Ripper:

https://github.com/openwall/john-packages/releases?utm_source=chatgpt.com -> mục winX64_1_JtR.zip -> giải nén -> D:\john\run\john.exe

Mở terminal: john -> hiện --help là oce

Cách tải Rainbow Crack:

http://project-rainbowcrack.com/ -> rainbowcrack-1.8-win64.zip -> giải nén

Chạy py hash_passwords.py để mã hóa 3 mật khẩu trong passwords.txt theo 3 kiểu khác nhau ra md5.txt, sha256.txt, argon2.txt

cd D:\Downloads\JtR\run rồi chạy với Diction Attack và Brute Attack (chỉ lấy được password: 123456 và password123 còn cái kia quá phức tạp chạy ra phải mất chục - triệu năm, ghi vào báo cáo vậy)

Dictionary Attack: sẽ chạy file rockyou.txt (14 triệu mật khẩu bị lộ)

-MD5:
.\john.exe --format=raw-md5 --wordlist="D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\rockyou.txt" --pot=md5_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\md5.txt"

show:
.\john.exe --show --format=raw-md5 --pot=md5_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\md5.txt"

-SHA256:
.\john.exe --format=raw-sha256 --wordlist="D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\rockyou.txt" --pot=sha256_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\sha256.txt"

show:
.\john.exe --show --format=raw-sha256 --pot=sha256_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\sha256.txt"

-Argon:
.\john.exe --wordlist="D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\rockyou.txt" --pot=argon2_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\argon2.txt"

show:
.\john.exe --show --pot=argon2_dict.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\argon2.txt"

Brute Attack:

-MD5:
.\john.exe --format=raw-md5 --incremental --session=md5bf --pot=md5_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\md5.txt"

show:
.\john.exe --show --format=raw-md5 --pot=md5_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\md5.txt"

-SHA256:
.\john.exe --format=raw-sha256 --incremental --session=sha256bf --pot=sha256_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\sha256.txt"

show:
.\john.exe --show --format=raw-sha256 --pot=sha256_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\sha256.txt"

-Argon:
.\john.exe --incremental --session=argon2bf --pot=argon2_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\argon2.txt"

show:
.\john.exe --show --pot=argon2_bf.pot "D:\NAM3_2025-2026\HK2_2025-2026\BMTT_HK2_2025-2026\CUOI_KY\argon2.txt"

Rainbow Attack chạy bằng rainbowcrack mới được nhưng chỉ hỗ trợ MD5, 2 cái kia k hỗ trợ Rainbow table

D:\Downloads\rainbowcrack-1.8-win64>rtgen md5 numeric 1 6 0 5000 5000 0
D:\Downloads\rainbowcrack-1.8-win64>rtsort .
D:\Downloads\rainbowcrack-1.8-win64>rcrack . -h e10adc3949ba59abbe56e057f20f883e -> ra 123456

còn password123 và Tr0ub4dor&3 thì k ra vì bên dưới

rtgen md5 loweralpha-numeric 1 12 0 50000 50000 0
rtsort .
rcrack . -h 482c811da5d5b4bc6d497ffa98491e38
rcrack . -h 4ece57a61323b52ccffdbef021956754

1. Bản chất rainbow table

👉 Rainbow table = tính trước hash của toàn bộ password

password → hash → lưu vào table

👉 Khi crack:

chỉ lookup → rất nhanh ⚡
💥 2. Vấn đề nằm ở “không gian password”
Với password123

Charset:

[a-z0-9] = 36 ký tự

Độ dài ≈ 10

👉 Số khả năng:
36^10 ≈ 3.6 × 10^15

👉 = 3.6 triệu tỷ password

💾 3. Nếu làm rainbow table

Giả sử:

mỗi entry chỉ 32 bytes (rất lạc quan)

👉 dung lượng:

3.6 × 10^15 × 32 bytes ≈ 115 petabytes

👉 = 115,000 TB 😅

⚡ 4. Thời gian tạo

Ngay cả nếu:

1 tỷ hash / giây

👉 vẫn cần:

~114 năm
