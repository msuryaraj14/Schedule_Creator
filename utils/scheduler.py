from datetime import timedelta

def build_schedule(tracks, daily_limit_hours):
    """Split tracks into daily study plans based on time limit."""
    daily_limit = daily_limit_hours * 3600
    schedule, day_plan = [], []
    day, total = 1, 0

    for track in tracks:
        if total + track["duration"] > daily_limit:
            schedule.append({"day": day, "plan": day_plan})
            day += 1
            day_plan, total = [], 0

        day_plan.append({
            "title": track["title"],
            "location": track["location"],
            "duration": str(timedelta(seconds=track["duration"]))
        })
        total += track["duration"]

    if day_plan:
        schedule.append({"day": day, "plan": day_plan})
    return schedule
