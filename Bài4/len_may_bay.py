"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    text = text.strip().upper()
    row = text[:-1]      
    letter = text[-1:] 

    if not row.isdecimal() or letter not in ("A", "B", "C", "D", "E", "F"):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    if not 1 <= int(row) <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return int(row), letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    name = name.strip().lower()
    for i in range(len(GROUPS)):
        if GROUPS[i].lower() == name:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdecimal():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    rank = group_rank(group)
    row, letter = parse_seat(seat)
    seat = f"{row}{letter}"

    for p in passengers:
        if p[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
        if p[2] == seat:
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, GROUPS[rank], seat])
    return ticket


def dung_sau(x, y):
    """True nếu khách x phải lên máy bay sau khách y."""
    nhom_x, nhom_y = group_rank(x[1]), group_rank(y[1])
    hang_x, chu_x = parse_seat(x[2])
    hang_y, chu_y = parse_seat(y[2])

    if nhom_x != nhom_y:
        return nhom_x > nhom_y   
    if hang_x != hang_y:
        return hang_x < hang_y   
    return chu_x > chu_y         


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    a = list(passengers)
    n = len(a)

    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and dung_sau(a[j], key):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key

    return a


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    k_text = k_text.strip()
    if not k_text.isdecimal() or not 1 <= int(k_text) <= len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    order = boarding_order(passengers)
    tickets = []
    for i in range(int(k_text)):
        tickets.append(order[i][0])
        passengers.remove(order[i])

    return tickets