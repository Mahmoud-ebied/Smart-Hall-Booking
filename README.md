# 🏫 Smart Hall Booking System

[🚀 اضغط هنا لتشغيل المشروع مباشرة](https://mahmoud-ebied.github.io/Smart-Hall-Booking/)

---
# Smart Hall Booking System

**Topic:** Greedy Algorithms — Activity Selection  
**Language:** Python 3  
**Type:** Educational console application

## Project idea
The program organizes requests to use one university hall. Each request contains an activity/person name, a start time, and a finish time. It selects the maximum number of bookings that do not overlap.

## Algorithm
1. Read all booking requests.
2. Sort requests by finish time (earliest finish first).
3. Select the first request.
4. Check the remaining requests in sorted order.
5. Accept a request if its start time is greater than or equal to the finish time of the last accepted request.
6. Display accepted and rejected requests.

A booking starting exactly when the previous booking finishes is allowed.

## How to run
Requires Python 3. No external libraries are needed.

```bash
python main.py
```

On Windows, you can also try:

```bash
py main.py
```

## Example input
Enter 5 requests:
- Lecture: 09:00–11:00
- Meeting: 10:00–12:00
- Workshop: 11:00–13:00
- Seminar: 13:00–15:00
- Training: 14:00–16:00

Expected accepted bookings:
- Lecture (09:00–11:00)
- Workshop (11:00–13:00)
- Seminar (13:00–15:00)

## Complexity
For `n` booking requests:
- Sorting: `O(n log n)`
- Selection scan: `O(n)`
- Overall time complexity: **`O(n log n)`**
- Extra space: **`O(n)`**

## Limitations
This educational model handles one hall and whole-hour times within one day. It does not include a database, user accounts, dates, or a graphical interface.

## Files
- `main.py` — Python source code.
- `README.md` — project explanation and run instructions.
- `Project_Summary_AR.txt` — short Arabic project summary.
