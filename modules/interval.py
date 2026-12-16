from datetime import date


def days(start, end):
    try:
        first = date.fromisoformat(start.strip().replace("/", "-"))
        second = date.fromisoformat(end.strip().replace("/", "-"))
    except ValueError:
        return "请输入有效的日期，例如 2026-01-01"
    return str(abs((second - first).days)) + " 天"
