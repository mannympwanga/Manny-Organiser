from pathlib import Path

folder = Path("samples_mixture")
folder.mkdir(exist_ok=True)

# Each sample has 4 tasks, one of each type:
# 1. Assigned + Date
# 2. Assigned + No Date
# 3. Not Assigned + Date
# 4. Not Assigned + No Date

data = [
    ("website", "Manny", "shorten homepage copy", "2027-01-13", "Thabo", "fix login bug", "book meeting room", "2027-01-15", "approve design"),
    ("birthday", "Lerato", "book hall", "2027-01-20", "Sipho", "buy drinks", "order cake", "2027-01-21", "arrange music"),
    ("client", "Manny", "update contact page", "2027-01-16", "Johan", "send logo", "send invoice", "2027-01-18", "schedule training"),
    ("lecture", "Manny", "complete tutorial 4", "2027-01-20", "Sipho", "share notes", "submit assignment", "2027-01-22", "read chapter 7"),
    ("personal", "Manny", "send CV", "2027-01-18", "Thandi", "buy groceries", "pay electricity", "2027-01-13", "call dentist"),
    ("standup", "Sarah", "send API keys", "2027-01-13", "Aisha", "review pull request", "fix payment bug", "2027-01-14", "update documentation"),
    ("youth", "Pastor John", "confirm hall", "2027-01-15", "Manny", "make posters", "prepare snacks", "2027-01-19", "lead worship"),
    ("study", "Manny", "finish Streamlit tutorial", "2027-01-15", "Sarah", "quiz Manny on APIs", "push to GitHub", "2027-01-16", "revise notes"),
    ("home", "Manny", "pay electricity", "2027-01-13", "Thandi", "clean kitchen", "fix leaking tap", "2027-01-20", "buy cleaning supplies"),
    ("project", "Aisha", "write introduction", "2027-01-21", "Johan", "make slides", "build prototype", "2027-01-23", "practice presentation"),
    ("marketing", "Sarah", "draft Instagram post", "2027-01-14", "Thabo", "schedule ads", "design poster", "2027-01-15", "check analytics"),
    ("budget", "Johan", "send invoices", "2027-01-17", "Sarah", "approve payments", "update spreadsheet", "2027-01-18", "check bank balance"),
    ("church", "Pastor John", "prepare sermon", "2027-01-18", "Manny", "set up sound", "arrange flowers", "2027-01-19", "welcome visitors"),
    ("exam", "Manny", "revise chapter 7", "2027-01-22", "Aisha", "book study room", "share past papers", "2027-01-20", "make flashcards"),
    ("interview", "Sarah", "do mock interview", "2027-01-25", "Thabo", "check portfolio", "print CV", "2027-01-24", "practice answers"),
    ("testing", "Thabo", "test login", "2027-01-15", "Manny", "fix bugs", "test payments", "2027-01-16", "write test report"),
    ("event", "Lerato", "confirm venue", "2027-01-20", "Manny", "arrange transport", "send invites", "2027-01-21", "arrange chairs"),
    ("car", "Manny", "renew licence", "2027-01-28", "Sipho", "check tyres", "book service", "2027-01-23", "wash car"),
    ("health", "Sarah", "collect prescription", "2027-01-14", "Manny", "buy vitamins", "book dentist", "2027-01-20", "schedule eye test"),
    ("library", "Manny", "return books", "2027-01-16", "Aisha", "renew membership", "pay fines", "2027-01-17", "reserve textbook"),
    ("football", "Sipho", "book field", "2027-01-18", "Thabo", "collect money", "confirm referee", "2027-01-18", "bring kits"),
    ("wedding", "Thandi", "order flowers", "2027-02-01", "Lerato", "help with seating", "confirm catering", "2027-02-03", "make playlist"),
    ("office", "Sarah", "label boxes", "2027-01-27", "Manny", "notify clients", "pack computers", "2027-01-27", "arrange transport"),
    ("training", "Sarah", "prepare slides", "2027-01-22", "Aisha", "send feedback form", "print handouts", "2027-01-23", "set up projector"),
    ("social", "Manny", "film video", "2027-01-15", "Sipho", "reply to comments", "post video", "2027-01-17", "edit video"),
    ("fundraiser", "Manny", "design flyer", "2027-01-25", "Pastor John", "thank donors", "announce fundraiser", "2027-01-26", "contact sponsors"),
    ("cleaning", "Manny", "clean kitchen", "2027-01-14", "Lerato", "take out trash", "vacuum lounge", "2027-01-15", "clean bathroom"),
    ("travel", "Sarah", "book accommodation", "2027-02-02", "Manny", "pack bags", "check car", "2027-02-05", "plan route"),
    ("bootcamp", "Aisha", "do HTML exercise", "2027-01-19", "Manny", "ask for help", "do Git exercise", "2027-01-21", "do Python exercise"),
    ("demo", "Thabo", "test demo account", "2027-01-21", "Sarah", "prepare questions", "send calendar invite", "2027-01-20", "prepare demo script"),
    ("school", "Manny", "submit forms", "2027-01-24", "Thandi", "sign permission slip", "pay school fees", "2027-01-25", "buy stationery"),
    ("garden", "Sipho", "buy seeds", "2027-01-18", "Sarah", "buy fertiliser", "water plants", "2027-01-20", "prepare soil"),
    ("music", "Manny", "practice guitar", "2027-01-16", "Thandi", "book rehearsal room", "print lyrics", "2027-01-17", "practice piano"),
    ("data", "Aisha", "capture data", "2027-01-23", "Johan", "backup file", "send report", "2027-01-25", "check errors"),
    ("security", "Sarah", "enable two-factor auth", "2027-01-16", "Manny", "check antivirus", "backup files", "2027-01-17", "update passwords"),
    ("cleanup", "Manny", "bring gloves", "2027-01-25", "Sipho", "organise volunteers", "get permission", "2027-01-22", "bring black bags"),
    ("course", "Lerato", "complete quiz", "2027-01-20", "Manny", "take notes", "join live session", "2027-01-21", "watch module 3"),
    ("launch", "Manny", "update website", "2027-02-02", "Thabo", "monitor sales", "write launch email", "2027-02-01", "test checkout"),
    ("dinner", "Manny", "buy dessert", "2027-01-19", "Thandi", "invite aunt", "cook main dish", "2027-01-19", "set table"),
    ("research", "Aisha", "analyse results", "2027-01-30", "Johan", "make graphs", "collect survey data", "2027-01-28", "write conclusion"),
    ("sports", "Lerato", "buy medals", "2027-02-04", "Thabo", "book field", "announce winners", "2027-02-07", "organise races"),
    ("bookclub", "Sarah", "choose next book", "2027-01-20", "Manny", "bring snacks", "prepare questions", "2027-01-28", "read chapters 1-3"),
    ("phone", "Sipho", "lend spare phone", "2027-01-15", "Sarah", "check warranty", "backup contacts", "2027-01-14", "take phone to shop"),
    ("visa", "Manny", "fill application form", "2027-02-04", "Lerato", "copy documents", "book appointment", "2027-02-05", "get passport photos"),
    ("charity", "Thandi", "sort clothes", "2027-01-27", "Manny", "take photos", "collect donations", "2027-01-26", "deliver parcels"),
    ("seo", "Manny", "update page titles", "2027-01-23", "Aisha", "check rankings", "write blog post", "2027-01-24", "research keywords"),
    ("teambuilding", "Thabo", "arrange transport", "2027-02-09", "Lerato", "confirm numbers", "book activity", "2027-02-08", "send programme"),
    ("graduation", "Thandi", "book photographer", "2027-03-02", "Manny", "invite family", "hire gown", "2027-03-01", "order invitations"),
    ("renovation", "Johan", "fix cupboards", "2027-02-13", "Sipho", "move furniture", "buy paint", "2027-02-11", "paint lounge"),
    ("final", "Manny", "upload mini project", "2027-01-26", "Sarah", "give feedback", "test live link", "2027-01-25", "review README"),
]

for i, (title, p1, t1, d1, p2, t2, t3, d3, t4) in enumerate(data, 1):
    text = f"""{title.title()} notes
{p1} to {t1} by {d1}
{p2} to {t2}
{t3.capitalize()} by {d3}
{t4.capitalize()}
"""
    filename = folder / f"{i:02d}-{title}.md"
    filename.write_text(text, encoding="utf-8")
    print(f"Created {filename}")

print(f"\nDone! {len(data)} files in samples_mixture/")
print("Each file = 4 tasks:")
print("1x Assigned + Date")
print("1x Assigned + No Date")
print("1x Not Assigned + Date")
print("1x Not Assigned + No Date")
print("\nIf you upload 10 files, you should get:")
print("Total: 40 | Needs Owner: 20 | No Due Date: 20")