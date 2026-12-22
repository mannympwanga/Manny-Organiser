import os
import re
import json

def summarise_with_ai(text):
    api_key = os.getenv("GROQ_API_KEY")
    if api_key:
        try:
            result = groq_parse(text, api_key)
            if result and result.get("actions"):
                return result
        except Exception as e:
            print(f"Groq failed, using fallback: {e}")
    return fallback_parse(text)

def groq_parse(text, api_key):
    from groq import Groq
    client = Groq(api_key=api_key)

    prompt = f"""
You are an organiser. Extract summary and action items from these notes.
Return ONLY valid JSON, no markdown, in this exact format:
{{"summary": "one sentence", "actions": [{{"task": "...", "owner": "Name or null", "due_date": "YYYY-MM-DD or null", "project": "General"}}]}}

Rules:
- If owner is not clearly named, owner must be null. Do not invent.
- If due date is not clearly given as a date, due_date must be null. Do not invent.
- Every task line is an action.

Notes:
{text}
"""
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    content = response.choices[0].message.content.strip()
    # Remove ```json fences if AI adds them
    content = re.sub(r"^```json\s*|\s*```$", "", content, flags=re.MULTILINE).strip()
    result = json.loads(content)

    # Safety check: if AI invented a date not in original text, remove it
    for a in result.get("actions", []):
        if a.get("due_date") and a["due_date"] not in text:
            a["due_date"] = None
        if a.get("owner") in ["Someone", "someone", "Unassigned", ""]:
            a["owner"] = None
        a.setdefault("project", "General")
        a.setdefault("priority", 0)
    return result

def fallback_parse(text):
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    if not lines:
        return {"summary": "Empty note", "actions": []}
    title = lines[0]
    action_lines = lines[1:] if len(lines) > 1 else lines
    actions = []
    date_pattern = re.compile(r"(\d{4}-\d{2}-\d{2})")
    owner_pattern = re.compile(r"^([A-Z][a-z]+(?: [A-Z][a-z]+)?) to (.+)$")

    for line in action_lines:
        due_date = None
        m = date_pattern.search(line)
        if m:
            due_date = m.group(1)
        clean = re.sub(r"\s+by\s+\d{4}-\d{2}-\d{2}", "", line).strip()
        clean = re.sub(r"\s+\d{4}-\d{2}-\d{2}", "", clean).strip()
        owner = None
        task = clean
        om = owner_pattern.match(clean)
        if om:
            owner = om.group(1)
            task = om.group(2).strip()
            task = task[0].upper() + task[1:] if task else task
        if len(task) < 3:
            continue
        actions.append({"task": task, "owner": owner, "due_date": due_date, "project": title.replace(" notes", "").strip() or "General", "priority": 0})

    return {"summary": f"{title}: {len(actions)} action(s) found.", "actions": actions}