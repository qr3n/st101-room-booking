def check(room, start, end, people):
    if not 0 <= start < end <= 1440:
        return 'time'
    duration = end - start
    if not 30 <= duration <= 120 or duration % 30:
        return 'duration'
    if not 1 <= people <= room['capacity']:
        return 'capacity'
    left, right = room['busy']
    return 'busy' if start < right and end > left else 'ok'
