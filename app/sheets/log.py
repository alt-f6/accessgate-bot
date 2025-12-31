from datetime import datetime, timezone

def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

def ensure_header(ws):
    header = ws.row_values(1)
    if header:
        return
    ws.append_row([
        "username",
        "user_id",
        "дошёл_до_фильтра",
        "попытался_выполнить",
        "прошёл_фильтр",
        "выполнил_платную_задачу",
        "сколько_задач_сделал",
        "спросил_про_больше",
        "комментарий",
        "updated_at",
    ])

def upsert_user_row(ws, *, username: str, user_id: int, data: dict):
    ensure_header(ws)

    rows = ws.get_all_values()
    user_row_index = None
    for i in range(2, len(rows) + 1):
        if rows[i - 1] and len(rows[i - 1]) >= 2 and rows[i - 1][1] == str(user_id):
            user_row_index = i
            break

    payload = {
        "username": username or "",
        "user_id": str(user_id),
        "дошёл_до_фильтра": data.get("reached_filter", False),
        "попытался_выполнить": data.get("attempted_test", False),
        "прошёл_фильтр": data.get("passed", False),
        "выполнил_платную_задачу": data.get("paid_done", False),
        "сколько_задач_сделал": data.get("paid_count", 0),
        "спросил_про_больше": data.get("asked_more", False),
        "комментарий": data.get("comment", ""),
        "updated_at": _now_iso(),
    }

    row_values = [
        payload["username"],
        payload["user_id"],
        "да" if payload["дошёл_до_фильтра"] else "нет",
        "да" if payload["попытался_выполнить"] else "нет",
        "да" if payload["прошёл_фильтр"] else "нет",
        "да" if payload["выполнил_платную_задачу"] else "нет",
        str(payload["сколько_задач_сделал"]),
        "да" if payload["спросил_про_больше"] else "нет",
        payload["комментарий"],
        payload["updated_at"],
    ]

    if user_row_index is None:
        ws.append_row(row_values)
    else:
        ws.update(f"A{user_row_index}:J{user_row_index}", [row_values])