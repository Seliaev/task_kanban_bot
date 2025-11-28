import re
from typing import Dict


def parse_report(text: str | None) -> Dict[str, str]:
    """
    Парсит входящий текст заявки с помощью регулярных выражений.

    Args:
        text: Текст сообщения или подписи к фото.

    Returns:
        Словарь с ключами: machine, alarm, problem, checked, severity.
    """
    if not text:
        text = ""

    data = {}

    # Machine
    machine_match = re.search(r"(?:Machine|Оборудование)[:\s-]*([^\n]*)", text, re.IGNORECASE)
    data['machine'] = machine_match.group(1).strip() if machine_match else "Unknown Machine"

    # Alarm
    alarm_match = re.search(r"(?:Alarm|Error|Ошибка|Code)[:\s-]*([^\n]*)", text, re.IGNORECASE)
    data['alarm'] = alarm_match.group(1).strip() if alarm_match else "No Error Code"

    # Problem
    problem_match = re.search(r"(?:Problem|Проблема)[:\s-]*([^\n]*)", text, re.IGNORECASE)
    data['problem'] = problem_match.group(1).strip() if problem_match else "No description"

    # What checked
    checked_match = re.search(r"(?:What checked|Что проверили)[:\s-]*([^\n]*)", text, re.IGNORECASE)
    data['checked'] = checked_match.group(1).strip() if checked_match else ""

    # Urgency determination
    urgency_match = re.search(r"(?:Urgency|Срочность)[:\s-]*([^\n]*)", text, re.IGNORECASE)
    raw_urgency = urgency_match.group(1).strip().lower() if urgency_match else "low"

    if "stop" in raw_urgency or "critical" in raw_urgency:
        data['severity'] = "🔴 Critical (Line Stop)"
    elif "medium" in raw_urgency or "slow" in raw_urgency:
        data['severity'] = "🟡 Medium (Performance Limited)"
    else:
        data['severity'] = "🟢 Low (Minor/Cosmetic)"

    return data