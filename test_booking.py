import csv
import json
from booking import check

with open('room.json') as source:
    room = json.load(source)
with open('cases.csv') as source:
    for count, row in enumerate(csv.DictReader(source), 1):
        actual = check(room, int(row['start']), int(row['end']), int(row['people']))
        assert actual == row['expected'], (row, actual)
print(count, 'checks passed')
