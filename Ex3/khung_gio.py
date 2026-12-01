import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def parse_hour(text):
    if not isinstance(text, str):
        return None
    value = text.strip()
    if len(value) != 5 or value[2] != ":":
        return None
    if not (value[0:2].isdigit() and value[3:5].isdigit()):
        return None
    hour = int(value[0:2])
    minute = int(value[3:5])
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0
    # Một lượt duyệt, 24 ô cố định => O(1) bộ nhớ phụ.
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    if sum(counts) == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."
    peak_hour = 0
    peak_count = counts[0]
    # Dùng > để khi hòa giữ giờ sớm hơn.
    for hour in range(1, 24):
        if counts[hour] > peak_count:
            peak_hour = hour
            peak_count = counts[hour]
    return (f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
            f"({peak_count} đơn). Bỏ qua {invalid_count} dòng lỗi.")


if __name__ == "__main__":
    sample_times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "20:59", "07:60", "9:05"]
    print('parse_hour(" 09:05 "):', parse_hour(" 09:05 "), '| parse_hour("24:10"):', parse_hour("24:10"))
    counts, invalid_count = count_by_hour(sample_times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid_count)
    print(peak_hour_message(sample_times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:01", "00:59", "23:00"]))
    print(peak_hour_message(["24:10", "07:60"]))
    print(peak_hour_message([]))
