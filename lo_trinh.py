SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    max_pos = len(route) + 1
    if pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")
    clean_name = check_name(name)

    target_index = pos - 1
    old_len = len(route)
    route.append(None)
    moves = 0
    # Dịch từ cuối về vị trí chèn để không ghi đè mất điểm dừng phía sau
    for j in range(old_len, target_index, -1):
        route[j] = route[j - 1]
        moves += 1
    route[target_index] = clean_name
    return moves


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    total = len(route)
    if pos < 1 or pos > total:
        raise ValueError(f"Vị trí phải từ 1 đến {total}")

    target_index = pos - 1
    removed_name = route[target_index]
    moves = 0
    # Dịch từ vị trí xóa lên cuối sang trái 1 ô rồi bỏ ô dư ở cuối
    for j in range(target_index, total - 1):
        route[j] = route[j + 1]
        moves += 1
    route.pop()
    return removed_name, moves


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    swaps = 0
    left = i
    right = j
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    total = len(route)
    if k < 1 or k > total:
        raise ValueError(f"Vị trí phải từ 1 đến {total}")
    split = k - 1
    if split == 0:
        return 0
    # Ba lần đảo đoạn tại chỗ: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả lộ trình
    swaps = 0
    swaps += reverse_range(route, 0, split - 1)
    swaps += reverse_range(route, split, total - 1)
    swaps += reverse_range(route, 0, total - 1)
    return swaps
