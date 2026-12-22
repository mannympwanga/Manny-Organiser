from datetime import date, datetime

def score_action(action):
    score = 0
    # Due soon = higher
    if action.get("due_date"):
        try:
            due = datetime.strptime(action["due_date"], "%Y-%m-%d").date()
            days = (due - date.today()).days
            if days <= 1: score += 50
            elif days <= 3: score += 30
            elif days <= 7: score += 15
        except: pass
    # Keywords
    task = action.get("task","").lower()
    if "urgent" in task or "blocking" in task: score += 30
    if "client" in task: score += 10
    return score