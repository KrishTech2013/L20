from datetime import date, datetime
from zoneinfo import ZoneInfo   # ✅ from standard library, not pytz

today = date.today()
now = datetime.now()

print(today)
print(now)
print(today.year, today.month, today.day)

timezones = ['Asia/Kolkata', 'UTC', 'US/Eastern']
for tz in timezones:
    current_time = datetime.now(ZoneInfo(tz))
    print(tz, ":", current_time)
