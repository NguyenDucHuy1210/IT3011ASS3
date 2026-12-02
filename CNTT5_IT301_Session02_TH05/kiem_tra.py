
import os as _os
import subprocess as _sp
import sys as _sys
import threading as _threading
KEYS = [
    "1\n",
    "3\n",
    "1\n",
    "5\n",
]

def run_limited(task, seconds, message):
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)

    if errors:
        raise errors[0]

    assert box, message
    return box[0]


def run_cli(seconds=10):
    keys = "\n".join(KEYS) + "\n"
    env = dict(_os.environ, PYTHONIOENCODING="utf-8")

    try:
        r = _sp.run(
            [_sys.executable, "main.py"],
            input=keys,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=seconds,
            env=env
        )
    except _sp.TimeoutExpired:
        raise AssertionError("main.py khong dung: kiem tra chuc nang Thoat va vong lap menu")

    if "NotImplementedError" in r.stderr:
        raise NotImplementedError

    assert "Traceback" not in r.stderr, "main.py dung vi loi: " + r.stderr.strip().split("\n")[-1]
    return r.stdout


def appear_in_order(out, lines):
    pos = 0

    for line in lines:
        k = out.find(line, pos)
        assert k >= 0, f'khong thay "{line}" (hoac xuat hien sai thu tu)'
        pos = k + len(line)


from quet_the import make_logs, parse_time, latest, add_swipe, count_card, busiest_hour, benchmark


def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message, f'bao "{error}", can "{message}"'
        return

    raise AssertionError(f'phai bao loi "{message}"')


def check_parse():
    assert [parse_time(t) for t in ["00:00", " 08:05", "23:59"]] == [0, 485, 1439]

    for bad in ["7:05", "24:00", "08:60", "08-30", "ab:cd", ""]:
        raises("Gio quet the phai co dang HH:MM tu 00:00 den 23:59",
               lambda: parse_time(bad))


def check_latest():
    logs = make_logs()

    assert latest(logs, 3) == [
        ["VT4096", 810],
        ["VT3001", 725],
        ["VT1024", 720]
    ]

    assert len(latest(logs, 20)) == 8 and logs == make_logs()


def check_add():
    logs = make_logs()