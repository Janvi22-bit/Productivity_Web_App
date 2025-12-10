import streamlit as st
import sqlite3
from datetime import date

# ---------------------------------------------------------
# DATABASE SETUP
# ---------------------------------------------------------
conn = sqlite3.connect("productivity.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS lessons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lesson TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS special_days (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    day TEXT,
    note TEXT
)
""")

conn.commit()


# ---------------------------------------------------------
# DARK MODE TOGGLE
# ---------------------------------------------------------
if "dark" not in st.session_state:
    st.session_state.dark = False

if st.sidebar.button("🌙 Toggle Dark Mode"):
    st.session_state.dark = not st.session_state.dark

if st.session_state.dark:
    st.markdown("""
    <style>
    body { background-color: #111; color: white; }
    </style>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------
def get_tasks():
    cur.execute("SELECT id, task FROM tasks ORDER BY id")
    return cur.fetchall()

def add_task(task):
    cur.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()

def delete_task(task_id):
    cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()


def reorder_tasks(new_order):
    cur.execute("DELETE FROM tasks")
    for t in new_order:
        cur.execute("INSERT INTO tasks (task) VALUES (?)", (t,))
    conn.commit()


# ---------------------------------------------------------
# UI
# ---------------------------------------------------------
st.title("✨ Productivity Web App")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📋 Tasks", "🗒 Notes", "📚 Lessons", "🎉 Special Days", "⏰ Reminders"]
)


# ---------------------------------------------------------
# TASKS TAB
# ---------------------------------------------------------
with tab1:
    st.header("📋 To-Do List")

    new_task = st.text_input("Add new task")

    if st.button("Add Task"):
        if new_task.strip():
            add_task(new_task)
            st.success("Task added!")
            st.rerun()

    tasks = get_tasks()

    st.subheader("Your tasks (use arrows to reorder):")

    for i, (tid, tname) in enumerate(tasks):
        col1, col2, col3 = st.columns([6, 1, 1])

        col1.write(f"🔹 {tname}")

        # move up
        if col2.button("⬆", key=f"up_{tid}") and i > 0:
            tasks[i], tasks[i - 1] = tasks[i - 1], tasks[i]
            reorder_tasks([t[1] for t in tasks])
            st.rerun()

        # delete
        if col3.button("🗑", key=f"del_{tid}"):
            delete_task(tid)
            st.rerun()


# ---------------------------------------------------------
# NOTES TAB
# ---------------------------------------------------------
with tab2:
    st.header("🗒 Notes")

    note = st.text_area("Write a note:")

    if st.button("Save Note"):
        if note.strip():
            cur.execute("INSERT INTO notes (note) VALUES (?)", (note,))
            conn.commit()
            st.success("Note saved!")
            st.rerun()

    cur.execute("SELECT id, note FROM notes")
    all_notes = cur.fetchall()

    for nid, n in all_notes:
        with st.expander(n[:30] + "..."):
            st.write(n)
            if st.button(f"Delete Note {nid}"):
                cur.execute("DELETE FROM notes WHERE id=?", (nid,))
                conn.commit()
                st.rerun()


# ---------------------------------------------------------
# LESSONS TAB
# ---------------------------------------------------------
with tab3:
    st.header("📚 Lessons")

    les = st.text_area("Add a lesson:")

    if st.button("Save Lesson"):
        if les.strip():
            cur.execute("INSERT INTO lessons (lesson) VALUES (?)", (les,))
            conn.commit()
            st.success("Lesson saved!")
            st.rerun()

    cur.execute("SELECT id, lesson FROM lessons")
    lessons = cur.fetchall()

    for lid, l in lessons:
        with st.expander(l[:30] + "..."):
            st.write(l)
            if st.button(f"Delete Lesson {lid}"):
                cur.execute("DELETE FROM lessons WHERE id=?", (lid,))
                conn.commit()
                st.rerun()


# ---------------------------------------------------------
# SPECIAL DAYS TAB
# ---------------------------------------------------------
with tab4:
    st.header("🎉 Special Days")

    d = st.date_input("Choose date")
    msg = st.text_input("What is special?")

    if st.button("Add Special Day"):
        cur.execute("INSERT INTO special_days (day, note) VALUES (?, ?)", (str(d), msg))
        conn.commit()
        st.success("Added!")
        st.rerun()

    cur.execute("SELECT id, day, note FROM special_days")
    days = cur.fetchall()

    for did, day, msg in days:
        st.write(f"🎉 **{day}** — {msg}")
        if st.button(f"Delete Day {did}"):
            cur.execute("DELETE FROM special_days WHERE id=?", (did,))
            conn.commit()
            st.rerun()


# ---------------------------------------------------------
# REMINDERS TAB
# ---------------------------------------------------------
with tab5:
    st.header("⏰ Today’s Reminders")

    today = str(date.today())

    cur.execute("SELECT day, note FROM special_days WHERE day=?", (today,))
    today_events = cur.fetchall()

    if today_events:
        for d, n in today_events:
            st.success(f"🎉 {n}")
    else:
        st.info("No special events today.")

    st.subheader("Pending tasks:")
    for _, t in get_tasks():
        st.warning(f"• {t}")

