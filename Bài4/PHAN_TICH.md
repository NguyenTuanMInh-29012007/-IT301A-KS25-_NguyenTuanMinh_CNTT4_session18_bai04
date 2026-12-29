# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output


| Chức năng                  | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ               | Thông báo trong các bẫy                                                                                                                                                                           |
| ---------------------------- | ----------------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 Xem thứ tự lên máy bay | Không                  | Danh sách dạng STT. mã vé, nhóm, ghế | Không                                                                                                                                                                                                |
| 2 Check-in hành khách      | str                     | Đã check-in ...                          | Mã vé phải có dạng VJ và 4 chữ số và không trùng, nhóm phải là Hỗ trợ đặc biệt, SkyBoss hoặc Thường, ghế gồm hàng 1-40 và chữ A-F, ghế đã có người thì không nhận |
| 3 Mời khách lên máy bay  | str                    | Mời lên máy bay: {...}                  | Số khách phải từ 1 đến số khách đang chờ                                                                                                                                                    |
| 4 Thoát                     | Không                  | Còn {...} khách chờ. Tạm biệt!        | Không                                                                                                                                                                                                |

## 2. Luồng chương trình

- MENU: Vietjet Air cho lặp vòng lặp để chọn đúng chức năng cho đến khi nhập 4 thoát chương trình:
  - 1 - Xem thứ tự lên máy bay: xếp trên bản chép rồi in danh sách có đánh số, danh sách gốc không đổi
  - 2 - Check-in hành khách: nhập mã vé, nhóm, ghế rồi validate, dữ liệu đúng mới append vào danh sách
  - 3 - Mời khách lên máy bay: nhập số khách k, lấy k người đầu theo thứ tự và xóa họ khỏi danh sách chờ
  - 4 - Thoát chương trình: in số khách còn chờ
- Dữ liệu sai thì in Lỗi: {thông báo} rồi quay lại menu

## 3. Khóa so sánh ba tiêu chí


| Thứ tự xét | Tiêu chí                   | Ai lên trước                                          |
| ------------- | ---------------------------- | -------------------------------------------------------- |
| 1             | Nhóm ưu tiên              | Hỗ trợ đặc biệt, rồi SkyBoss, rồi Thường        |
| 2             | Hàng ghế (khi cùng nhóm) | Hàng lớn hơn (cuối máy bay)                         |
| 3             | Chữ ghế (khi cùng hàng)  | Chữ đứng trước trong bảng chữ cái, từ A đến F |

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

**Giải thuật:** lấy từng khách làm key, dời những khách đứng trước mà phải lên sau key sang phải một ô, rồi chèn key vào chỗ trống

**Lưu đồ:** Bắt đầu đến chép danh sách, i = 1 nếu còn i < n thì key = a[i], j = i - 1 đến khi j >= 0 và a[j] phải lên sau key thì dời a[j] sang phải, giảm j , chèn key vào a[j + 1] rồi tăng i và lặp lại , hết thì trả danh sách mới

**Chạy tay với dữ liệu mẫu:**


| Bước    | Key    | Danh sách sau khi chèn                       |
| --------- | ------ | ---------------------------------------------- |
| Ban đầu | Không | VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006 |
| i = 1     | VJ1002 | VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006 |
| i = 2     | VJ1003 | VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006 |
| i = 3     | VJ1004 | VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006 |
| i = 4     | VJ1005 | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006 |
| i = 5     | VJ1006 | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |
