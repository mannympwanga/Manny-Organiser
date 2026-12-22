import streamlit as st
from pathlib import Path
from datetime import date, datetime, timedelta
from organiser.ai import summarise_with_ai
from organiser.db import save_note, get_all_actions, toggle_done, clear_all, delete_actions, update_priority, update_owner, update_due_date, get_all_notes, delete_note
from organiser.priority import score_action

st.set_page_config(page_title="AI Organiser", layout="wide")
st.title("🧠 My AI Organiser")
st.caption("Paste messy notes → get a summary, actions, and a plan for today.")

def load_sample():
    sample_path = Path("samples/01-meeting.md")
    if sample_path.exists():
        st.session_state["notes_text"] = sample_path.read_text()
    else:
        st.session_state["notes_text"] = "Manny to shorten homepage copy by 2027-01-13.\nThabo to fix login bug urgent\nSomeone needs to book meeting room"

def clear_text():
    st.session_state["notes_text"] = ""

def clear_filters():
    st.session_state["filter_search"] = ""
    st.session_state["filter_owner"] = "All"
    st.session_state["filter_project"] = "All"
    st.session_state["filter_priority"] = "All"
    st.session_state["filter_status"] = "All"
    st.session_state["filter_due"] = "All"
    st.session_state["filter_sort"] = "Priority (high first)"

tab1, tab2 = st.tabs(["+ New Notes", "✅ All Actions"])

# ================= TAB 1 =================
with tab1:
    st.button("Try a sample note", on_click=load_sample)
    st.subheader("Option 1: Upload multiple notes")
    uploaded_files = st.file_uploader("Choose .txt or .md files", type=["txt", "md"], accept_multiple_files=True, key="uploader")
    if uploaded_files and st.button("Organise all uploaded notes", type="primary"):
        total = 0
        for f in uploaded_files:
            text_content = f.read().decode("utf-8")
            with st.spinner(f"Reading {f.name}..."):
                result = summarise_with_ai(text_content)
                for a in result.get("actions", []):
                    a["priority"] = score_action(a)
                save_note(text_content, result)
                total += len(result.get("actions", []))
                st.write(f"✅ **{f.name}** — {len(result.get('actions', []))} actions")
        st.success(f"Done! Added {total} actions from {len(uploaded_files)} notes. Go to All Actions tab.")

    st.divider()
    st.subheader("Option 2: Paste notes")
    st.caption("Paste 1 note, OR multiple separated by a line with just ---")
    text = st.text_area("Paste notes", height=250, key="notes_text")
    col1, col2 = st.columns([1, 1])
    with col1:
        organise_clicked = st.button("Organise pasted notes", type="primary")
    with col2:
        st.button("Clear text box", on_click=clear_text)

    if organise_clicked:
        if not text.strip():
            st.warning("Paste some notes first")
        else:
            notes_list = [n.strip() for n in text.split("\n---\n") if n.strip()] or [text.strip()]
            count = 0
            for idx, one_note in enumerate(notes_list, 1):
                result = summarise_with_ai(one_note)
                st.subheader(f"Note {idx} Summary" if len(notes_list) > 1 else "Summary")
                st.write(result.get("summary", ""))
                for a in result.get("actions", []):
                    a["priority"] = score_action(a)
                    st.write(f"- **{a.get('task')}** — {a.get('owner') or 'Unassigned'} | Due: {a.get('due_date') or 'No date'} | Priority: {a['priority']}")
                save_note(one_note, result)
                count += len(result.get("actions", []))
            st.success(f"Saved {count} actions from {len(notes_list)} note(s). Go to All Actions.")

# ================= TAB 2 =================
with tab2:
    actions = get_all_actions()

    col_stats, col_clear = st.columns([3, 1])
    with col_stats:
        if actions:
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Total", len(actions))
            c2.metric("Done", len([a for a in actions if a["done"]]))
            c3.metric("To Do", len([a for a in actions if not a["done"]]))
            c4.metric("Needs Owner", len([a for a in actions if not a.get("owner")]))
        else:
            st.info("No actions yet. Add notes in Tab 1.")
    with col_clear:
        st.write("")
        if st.button("🗑️ Clear All Notes"):
            st.session_state["confirm_clear"] = True

    if st.session_state.get("confirm_clear"):
        st.warning("Are you sure? This deletes ALL notes and actions.")
        col_yes, col_no = st.columns([1, 4])
        with col_yes:
            if st.button("Yes, clear everything", type="primary", on_click=clear_text):
                clear_all()
                st.session_state["confirm_clear"] = False
                st.rerun()
        with col_no:
            if st.button("Cancel"):
                st.session_state["confirm_clear"] = False
                st.rerun()

    if actions and st.button("✨ Plan My Day", type="primary"):
        todo_list = [a for a in actions if not a["done"]]
        top = sorted(todo_list, key=lambda x: x.get("priority", 0), reverse=True)[:3]
        rest = sorted(todo_list, key=lambda x: x.get("priority", 0), reverse=True)[3:]
        st.subheader("Your Top 3 for Today")
        for i, a in enumerate(top, 1):
            st.write(f"**{i}. {a['task']}** — {a['owner'] or 'Unassigned'} | Due: {a['due_date'] or 'No date'} | Priority: {a['priority']}")
        if rest:
            st.subheader("Later")
            for a in rest[:10]:
                st.write(f"- {a['task']} — {a['owner'] or 'Unassigned'} | Due: {a['due_date'] or 'No date'}")
        needs_owner = [a for a in todo_list if not a.get("owner")]
        if needs_owner:
            st.subheader("⚠️ Needs Owner")
            for a in needs_owner[:10]:
                st.write(f"- {a['task']}")

    st.divider()

    with st.expander("Delete a whole note (and all its actions)"):
        notes = get_all_notes()
        if not notes:
            st.write("No notes saved yet.")
        else:
            note_options = {f"Note #{n['id']}: {(n['summary'] or n['raw_text'][:60])}": n['id'] for n in notes}
            selected_label = st.selectbox("Select note to delete", list(note_options.keys()))
            if st.button("Delete selected note"):
                delete_note(note_options[selected_label])
                st.rerun()

    # ---------- POWERFUL FILTERS ----------
    st.subheader("🔍 Filter Actions")
    owners = sorted(set(a["owner"] for a in actions if a.get("owner")))
    projects = sorted(set(a["project"] for a in actions if a.get("project")))

    f1, f2, f3 = st.columns(3)
    search = f1.text_input("Search task", placeholder="e.g. login, cake, CV", key="filter_search")
    owner_filter = f2.selectbox("Owner", ["All", "Unassigned"] + owners, key="filter_owner")
    project_filter = f3.selectbox("Project", ["All"] + projects, key="filter_project")

    f4, f5, f6, f7 = st.columns(4)
    priority_filter = f4.selectbox("Priority", ["All", "10 Urgent", "8 High", "5 Med", "3 Low", "0 Low"], key="filter_priority")
    status_filter = f5.selectbox("Status", ["All", "To Do", "Done"], key="filter_status")
    due_filter = f6.selectbox("Due date", ["All", "Has date", "No date", "Overdue", "Due in 7 days"], key="filter_due")
    sort_filter = f7.selectbox("Sort by", ["Priority (high first)", "Due date (soonest first)", "Owner A-Z", "Project A-Z"], key="filter_sort")

    st.button("Clear all filters", on_click=clear_filters)

    # Apply filters one by one
    filtered = actions
    if search:
        filtered = [a for a in filtered if search.lower() in (a["task"] or "").lower()]
    if owner_filter == "Unassigned":
        filtered = [a for a in filtered if not a.get("owner")]
    elif owner_filter != "All":
        filtered = [a for a in filtered if a.get("owner") == owner_filter]
    if project_filter != "All":
        filtered = [a for a in filtered if a.get("project") == project_filter]
    if priority_filter != "All":
        p_value = int(priority_filter.split()[0])
        filtered = [a for a in filtered if a.get("priority") == p_value]
    if status_filter == "To Do":
        filtered = [a for a in filtered if not a["done"]]
    elif status_filter == "Done":
        filtered = [a for a in filtered if a["done"]]
    if due_filter == "Has date":
        filtered = [a for a in filtered if a.get("due_date")]
    elif due_filter == "No date":
        filtered = [a for a in filtered if not a.get("due_date")]
    elif due_filter in ["Overdue", "Due in 7 days"]:
        today = date(2027, 1, 12)  # demo today, change to date.today() for real use
        def parse_due(a):
            try:
                return datetime.strptime(str(a["due_date"])[:10], "%Y-%m-%d").date()
            except:
                return None
        if due_filter == "Overdue":
            filtered = [a for a in filtered if parse_due(a) and parse_due(a) < today and not a["done"]]
        else:
            filtered = [a for a in filtered if parse_due(a) and today <= parse_due(a) <= today + timedelta(days=7)]

    # Sort
    if sort_filter == "Priority (high first)":
        filtered = sorted(filtered, key=lambda x: x.get("priority", 0), reverse=True)
    elif sort_filter == "Due date (soonest first)":
        filtered = sorted(filtered, key=lambda x: x.get("due_date") or "9999-12-31")
    elif sort_filter == "Owner A-Z":
        filtered = sorted(filtered, key=lambda x: (x.get("owner") or "ZZZ Unassigned").lower())
    elif sort_filter == "Project A-Z":
        filtered = sorted(filtered, key=lambda x: (x.get("project") or "").lower())

    st.write(f"**Showing {len(filtered)} of {len(actions)} actions**")

    # ---------- ACTION LIST ----------
    selected_to_delete = []
    if filtered:
        for a in filtered:
            with st.container(border=True):
                col_select, col_done, col_task, col_priority = st.columns([0.6, 0.6, 4, 1.2])
                if col_select.checkbox("Select", key=f"select_{a['id']}"):
                    selected_to_delete.append(a['id'])
                done = col_done.checkbox("Done", value=bool(a["done"]), key=f"done_{a['id']}")
                if done != bool(a["done"]):
                    toggle_done(a["id"], done)
                    st.rerun()
                task_text = f"~~{a['task']}~~" if a["done"] else f"**{a['task']}**"
                col_task.write(f"{task_text}\nProject: {a['project']}")
                priority_options = [0, 3, 5, 8, 10]
                current = a['priority'] if a['priority'] in priority_options else min(priority_options, key=lambda x: abs(x - a['priority']))
                new_priority = col_priority.selectbox("Priority", options=priority_options, index=priority_options.index(current), key=f"priority_{a['id']}", format_func=lambda x: {0:"0 Low",3:"3",5:"5 Med",8:"8 High",10:"10 Urgent"}[x])
                if new_priority != a['priority']:
                    update_priority(a['id'], new_priority)
                    st.rerun()

                col_owner, col_date, col_nodate = st.columns([2, 2, 1])
                new_owner = col_owner.text_input("Assign to", value=a['owner'] or "", placeholder="e.g. Manny", key=f"owner_{a['id']}")
                if (new_owner.strip() or None) != (a['owner'] or None):
                    if st.session_state.get(f"owner_saved_{a['id']}") != new_owner:
                        update_owner(a['id'], new_owner)
                        st.session_state[f"owner_saved_{a['id']}"] = new_owner
                        st.rerun()

                existing_date = None
                if a['due_date']:
                    try:
                        existing_date = datetime.strptime(str(a['due_date'])[:10], "%Y-%m-%d").date()
                    except:
                        existing_date = None
                no_date = col_nodate.checkbox("No date", value=(existing_date is None), key=f"nodate_{a['id']}")
                if no_date:
                    if a['due_date'] is not None:
                        update_due_date(a['id'], None)
                        st.rerun()
                    col_date.write("Due: No date set")
                else:
                    picked = col_date.date_input("Due date", value=existing_date or date.today(), key=f"due_{a['id']}")
                    if picked.isoformat() != a['due_date']:
                        update_due_date(a['id'], picked.isoformat())
                        st.rerun()

        if selected_to_delete:
            st.warning(f"{len(selected_to_delete)} selected")
            if st.button(f"🗑️ Delete {len(selected_to_delete)} selected", type="primary"):
                delete_actions(selected_to_delete)
                st.rerun()
    elif actions:
        st.warning("No actions match these filters. Click Clear all filters.")