"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    normalized_code = code.strip().upper()
    if (len(normalized_code) != 7 or normalized_code[:3] != "PNJ"
            or any(character not in "0123456789" for character in normalized_code[3:])):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return normalized_code


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    target_code = check_code(code)
    lo = 0
    hi = len(items) - 1
    checks = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        checks += 1
        current_code = items[mid][0]
        if current_code == target_code:
            return mid, checks
        if current_code < target_code:
            lo = mid + 1
        else:
            hi = mid - 1

    return None, checks


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    target_code = check_code(code)
    lo = 0
    hi = len(items)

    # Tìm điểm đầu tiên có mã không nhỏ hơn mã cần chèn.
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] < target_code:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    normalized_code = check_code(code)
    normalized_name = name.strip()
    if not 1 <= len(normalized_name) <= 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")

    position = insert_position(items, normalized_code)
    if position < len(items) and items[position][0] == normalized_code:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")

    items.insert(position, (normalized_code, normalized_name))
    return normalized_code, position
