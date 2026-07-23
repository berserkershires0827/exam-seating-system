import random

ROWS, COLS = 8, 8

def allocate(students):
    seats = [[None for _ in range(COLS)] for _ in range(ROWS)]
    student_list = list(students.items())
    random.shuffle(student_list)

    def is_valid(r, c, subject):
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                neighbor = seats[nr][nc]
                if neighbor and neighbor["subject"] == subject:
                    return False
        return True

    idx = 0
    for r in range(ROWS):
        for c in range(COLS):
            while idx < len(student_list):
                sid, info = student_list[idx]
                if is_valid(r, c, info["subject"]):
                    seats[r][c] = {"id": sid, "name": info["name"], "subject": info["subject"]}
                    idx += 1
                    break
                else:
                    idx += 1
    return seats
