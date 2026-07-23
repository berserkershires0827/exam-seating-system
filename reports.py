def generate(students, seating_plan):
    total = sum(1 for row in seating_plan for seat in row if seat)
    per_subject = {}
    for sid, info in students.items():
        subj = info["subject"]
        per_subject[subj] = per_subject.get(subj, 0) + 1

    conflict_free = True
    for r in range(len(seating_plan)):
        for c in range(len(seating_plan[0])):
            seat = seating_plan[r][c]
            if seat:
                subj = seat["subject"]
                for dr, dc in [(0,1),(1,0),(-1,0),(0,-1)]:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < len(seating_plan) and 0 <= nc < len(seating_plan[0]):
                        neighbor = seating_plan[nr][nc]
                        if neighbor and neighbor["subject"] == subj:
                            conflict_free = False

    return {
        "total_allocated": total,
        "per_subject_summary": per_subject,
        "conflict_free": conflict_free
    }
