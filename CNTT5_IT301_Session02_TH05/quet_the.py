
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        raise ValueError("Giờ quẹt thẻ phải có dạng HH:MM từ 00:00 đến 23:59")

    hour_text = text[:2]
    minute_text = text[3:]

    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ quẹt thẻ phải có dạng HH:MM từ 00:00 đến 23:59")

    hour = int(hour_text)
    minute = int(minute_text)

    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ quẹt thẻ phải có dạng HH:MM từ 00:00 đến 23:59")

    return hour * 60 + minute


def latest(logs, k):
    if k > len(logs):
        k = len(logs)

    result = []

    for i in range(len(logs) - 1, len(logs) - k - 1, -1):
        result.append(logs[i][:])

    return result


def add_swipe(logs, card, time_text):
    card = card.strip().upper()

    if len(card) != 6 or card[:2] != "VT" or not card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )

    log = [card, minute]
    logs.append(log)
    return log[:]


def count_card(logs, card):
    card = card.strip().upper()
    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    if not logs:
        return None, 0

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    best_hour = 0
    best_count = counts[0]

    for hour in range(1, 24):
        if counts[hour] > best_count:
            best_hour = hour
            best_count = counts[hour]

    return best_hour, best_count


def benchmark(sizes, number=10):
    """Đo bằng timeit với từng kích thước dữ liệu."""
    rows = []

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        ) / number * 1000