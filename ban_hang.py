"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    # Chuẩn hóa mã: bỏ khoảng trắng hai đầu, đổi thành chữ in hoa
    code = code_text.strip().upper()
    if code not in menu:  # tra dict: O(1), không duyệt thực đơn
        raise ValueError(f"Không có món {code}")
    # Số ly phải là số nguyên (loại "2.5", chữ, rỗng) và nằm trong 1..20
    try:
        qty = int(qty_text.strip())
    except ValueError:
        raise ValueError("Số ly phải từ 1 đến 20")
    if qty < 1 or qty > 20:
        raise ValueError("Số ly phải từ 1 đến 20")
    # Dữ liệu hợp lệ mới cộng dồn vào dict đếm (lỗi thì sales không đổi)
    sales[code] = sales.get(code, 0) + qty
    return menu[code][0], sales[code]


def shift_report(menu, sales):
    """Các dòng thống kê: mỗi món đã bán (theo thứ tự thực đơn) và dòng tổng doanh thu."""
    lines = []
    total = 0
    # Duyệt thực đơn (cố định 5 món) để giữ thứ tự thực đơn
    for code, (name, price) in menu.items():
        if code in sales:
            qty = sales[code]
            revenue = qty * price
            total += revenue
            lines.append(f"{name}: {qty} ly, {money(revenue)}đ")
    lines.append(f"Tổng doanh thu: {money(total)}đ")
    return lines


def best_sellers(menu, sales):
    """Tên các món bán nhiều ly nhất (bằng nhau thì liệt kê hết, theo thứ tự thực đơn) và số ly."""
    if not sales:
        raise ValueError("Ca này chưa bán món nào")
    top = max(sales.values())
    # Duyệt thực đơn để các món bằng nhau xếp đúng thứ tự thực đơn
    names = [name for code, (name, _) in menu.items() if sales.get(code) == top]
    return names, top