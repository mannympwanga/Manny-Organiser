# AI Organiser



A small AI-powered tool I would actually use to turn messy notes into a summary, a prioritised action list, and a plan for today.

I built this for the Pro-AI mini project. It is not just a summariser — you can upload many notes at once, filter them, assign owners, set due dates, change priority, and delete tasks. If the AI misses an owner or date, you can fix it yourself.

**Live demo:**[ ](https://manny-organiser-9fnkmb4ljjalkd2tdmglvg.streamlit.app/)[]
**GitHub repo:** [https://github.com/mannympwanga/Manny-Organise]

## How to run it

1. Clone this repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txtOptional but recommended: set a free Groq API keyWindows PowerShell:powershell     $env:GROQ_API_KEY="gsk_your_key_here"Mac / Linux:bash     export GROQ_API_KEY="gsk_your_key_here"Without a key it still runs using a rule-based fallback parser, so a reviewer can test it with no setup.
4. Run:bash   python -m streamlit run app.pyOn Windows I used python -m streamlit because streamlit was not on my PATH after a user install.

What it does

Add notes — 3 ways
Try a sample note button for a 30-second demoUpload multiple files at once: upload .txt / .md files, for example all samples in samples_mixture/Paste notes: paste 1 note, or paste multiple notes separated by a line with just ---AI extraction
Summary for each noteAction items with task, owner, due date, and project where givenIf owner is not named, it shows Unassigned — it does not invent a personIf due date is not given, it shows No date — it does not invent a dateAll Actions — manage like a real organiser

Plan My Day: shows Top 3 for today by priority, then Later, then Needs OwnerPowerful filters: search task text, filter by Owner (including Unassigned), Project, Priority, Status (To Do / Done), and Due date (Has date / No date / Overdue / Due in 7 days), sort by priority, due date, owner, or project, with "Showing X of Y actions" and Clear all filtersAssign it: type a name in "Assign to" to assign an unassigned taskAdd due date: use the date picker, or tick "No date" to clear itChange priority: Low / Med / High / Urgent dropdown, Plan My Day updates immediatelySelect to delete: tick Select on multiple actions and delete them togetherDelete a whole note: delete a note and all its actionsClear All Notes: reset everything with a confirmation, useful for testingMark done: tick Done, it stays saved after refreshStats at the top: Total, Done, To Do, Needs OwnerData is saved in SQLite (organiser.db) so actions persist across notes and sessions.

Priority scoring

Priority is not random. In organiser/priority.py:

Keywords like urgent, blocking, asap, important, client increase priorityDue date closeness increases priorityScore is snapped to 0 Low, 3, 5 Med, 8 High, 10 Urgent so it matches the dropdownUser can override priority manually if AI gets it wrongSamples and testing

I tested on more than the 3 required samples:
samples/ — meeting, voice note, study plansamples_assigned/ — 50 different notes where every task has a person + datesamples_mixture/ — 50 different notes with a mixture in each file:Assigned + dateAssigned + no dateNot assigned + dateNot assigned + no dateExample mixture test: uploading 10 mixture files should give 40 total actions, 20 Needs Owner, 20 No Due Date. This helped me check filters, assign owner, and due date editing.

Sample types include meetings, WhatsApp chats, client emails, lecture notes, standups, personal errands, church/volunteer planning, and study plans.

Decisions I made and why

Streamlit over Flask/React: I had 6-8 hours. Streamlit let me focus on AI logic and organiser features instead of frontend boilerplate.Groq + fallback parser: Groq free tier is fast. Fallback means the app never breaks and never returns 0 actions if there is no API key or Groq fails.SQLite: No setup, persists across sessions, perfect for a personal organiser.Editable actions: AI will miss owners/dates in messy notes. Instead of pretending AI is perfect, I let the user assign owner, set due date, and change priority.Filters + Plan My Day: A long list is not helpful. Filters and Top 3 turn notes into a decision about what to do today.

How I used AI to build it

I used Meta AI to plan the structure, draft the parser, debug Streamlit errors, and generate test samples. I tested every suggestion by running the app, uploading samples, and checking filters. I rewrote code I did not understand and fixed errors myself, for example:
streamlit command not recognised on Windows — fixed with python -m streamlit run app.pyCircular import when I pasted app.py import into db.py — fixed by separating db.py and app.py properlyStreamlitWidgetAlreadyInstantiatedError when clearing text box — fixed using on_click callbacks

One place AI got it wrong

The LLM invented a due date for a task where the notes gave no date, and in another test my first parser returned 0 actions for 50 uploaded files.

I fixed both:

Added validation in organiser/ai.py: if the AI due date is not actually in the original text, set it to null. If owner is "Someone", set it to null / Unassigned.Added a reliable fallback parser that extracts owner with a pattern like "Manny to ..." and date with a YYYY-MM-DD pattern, so upload never silently adds 0 actions.

This taught me to check AI output against the original text instead of trusting it.

Project structure

app.py                  # Streamlit UI: upload, paste, filters, Plan My Day
organiser/
  ai.py                 # Groq extraction + fallback parser + validation
  db.py                 # SQLite: save, clear, delete, update owner/date/priority
  priority.py           # Priority scoring
samples/                # 3 main samples
samples_assigned/       # 50 assigned + date samples
samples_mixture/        # 50 mixture samples
requirements.txt
README.md

What I would improve with more time

Calendar view for due dates
Ask questions about past notes
Edit task text and project in the UI
Export actions to CSV / Google Calendar
User accounts so each person sees only their tasks
