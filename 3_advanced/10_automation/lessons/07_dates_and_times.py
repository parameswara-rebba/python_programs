# Lesson: Dates and times
# Run it from the repo root:  python 3_advanced/10_automation/lessons/07_dates_and_times.py

"""datetime handles dates, times and durations; strftime/strptime convert them to and from text."""

from datetime import date, datetime, timedelta, timezone

today = date(2026, 12, 21)                          # fixed date so the output is always the same
print(today, today.year, today.month, today.day)
print(today.strftime("%d/%m/%Y"), today.strftime("%A, %d %B %Y"))
print(today.weekday(), "(Monday is 0)")

deadline = today + timedelta(days=30)
print("30 days later:", deadline)
print("days until new year:", (date(2027, 1, 1) - today).days)

moment = datetime(2026, 12, 21, 14, 30)
print(moment.isoformat(), moment.strftime("%H:%M"))
parsed = datetime.strptime("21-12-2026 09:15", "%d-%m-%Y %H:%M")   # text -> datetime
print(parsed, parsed + timedelta(hours=2, minutes=30))

now_utc = datetime.now(timezone.utc)                # time zone aware "now"
print("now is", now_utc.year >= 2024)

start = datetime(2026, 12, 21, 9, 0)
end = datetime(2026, 12, 21, 17, 45)
worked = end - start
print("worked", worked, "=", worked.total_seconds() / 3600, "hours")
