import streamlit as st
import sqlite3
from datetime import date
import streamlit_ace as ace
from streamlit_sortables import sort_items

st.set_option('server.enableCORS', False)
st.set_option('server.enableXsrfProtection', False)
st.write("App Loaded ✔ If it stops here, backend crashed.")


# ---------------------------------------------------------
# DATABASE SETUP
# ---------------------------------------------------------
conn = sqlite3.connect("productivity.db")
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
# THEME (LIGHT / DARK)
# ---------------------------------------------------------
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

mode = st.sidebar.toggle("🌙 Dark Mode", st.session_state.dark_mode)

st.session_state.dark_mode = mode
theme = "dark" if mode else "light"

# CSS FOR STYLING + ANIMATION
st.markdown(f"""
    <style>
    body {{
        background-color: {"#0e1117" if mode else "#ffffff"};
        color: {"white" if mode else "black"};
    }}
    .task-box:hover {{
        transform: scale(1.02);
        transition: 0.2s;
    }}
    </style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------
def get_tasks():
    cur.execute("SELECT id, task FROM tasks")
    return cur.fetchall()

def add_task(task):
    cur.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()

def delete_task(task_id):
    cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()

def update_task(new_list):
    cur.execute("DELETE FROM tasks")
    for t in new_list:
        cur.execute("INSERT INTO tasks (task) VALUES (?)", (t,))
    conn.commit()


def get_notes():
    cur.execute("SELECT id, note FROM notes")
    return cur.fetchall()

def add_note(note):
    cur.execute("INSERT INTO notes (note) VALUES (?)", (note,))
    conn.commit()

def delete_note(note_id):
    cur.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()


def get_lessons():
    cur.execute("SELECT id, lesson FROM lessons")
    return cur.fetchall()

def add_lesson(lesson):
    cur.execute("INSERT INTO lessons (lesson) VALUES (?)", (lesson,))
    conn.commit()

def delete_lesson(lesson_id):
    cur.execute("DELETE FROM lessons WHERE id=?", (lesson_id,))
    conn.commit()


def get_days():
    cur.execute("SELECT id, day, note FROM special_days")
    return cur.fetchall()

def add_day(d, n):
    cur.execute("INSERT INTO special_days (day, note) VALUES (?, ?)", (d, n))
    conn.commit()

def delete_day(day_id):
    cur.execute("DELETE FROM special_days WHERE id=?", (day_id,))
    conn.commit()


# ---------------------------------------------------------
# PAGE UI
# ---------------------------------------------------------
st.title("✨ Productivity App — To-Do | Notes | Lessons | Special Days")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📋 Tasks", "🗒 Notes", "📚 Lessons", "🎉 Special Days", "⏰ Today's Reminders"]
)

# ---------------------------------------------------------
# TASKS TAB
# ---------------------------------------------------------
with tab1:
    st.header("📋 To-Do Tasks")

    new_task = st.text_input("Add a new task")
    if st.button("➕ Add Task"):
        if new_task.strip():
            add_task(new_task)
            st.success("Task added!")
        else:
            st.warning("Task cannot be empty.")
        st.rerun()

    st.subheader("Your Tasks (Drag to Reorder):")

    tasks = [t[1] for t in get_tasks()]
    ids = [t[0] for t in get_tasks()]

    if tasks:
        sorted_tasks = sort_items(tasks, direction="vertical")

        if sorted_tasks != tasks:
            update_task(sorted_tasks)
            st.rerun()

        for i, (task_id, task_name) in enumerate(get_tasks()):
            col1, col2 = st.columns([8, 1])
            col1.write(f"📝 {task_name}")
            if col2.button("🗑", key=f"del_task_{task_id}"):
                delete_task(task_id)
                st.rerun()
    else:
        st.info("No tasks yet!")


# ---------------------------------------------------------
# NOTES TAB
# ---------------------------------------------------------
with tab2:
    st.header("🗒 Notes")

    note = st.text_area("Write a note:")
    if st.button("➕ Add Note"):
        if note.strip():
            add_note(note)
            st.success("Note saved!")
            st.rerun()

    st.subheader("Your Notes:")
    for nid, ntext in get_notes():
        with st.expander(ntext[:30] + "..."):
            st.write(ntext)
            if st.button("🗑 Delete", key=f"note_{nid}"):
                delete_note(nid)
                st.rerun()


# ---------------------------------------------------------
# LESSONS TAB
# ---------------------------------------------------------
with tab3:
    st.header("📚 Lessons Learned")

    lesson = st.text_area("Add a lesson learned:")
    if st.button("➕ Add Lesson"):
        if lesson.strip():
            add_lesson(lesson)
            st.success("Lesson added!")
            st.rerun()

    st.subheader("Saved Lessons:")
    for lid, ltext in get_lessons():
        with st.expander(ltext[:30] + "..."):
            st.write(ltext)
            if st.button("🗑 Delete Lesson", key=f"lesson_{lid}"):
                delete_lesson(lid)
                st.rerun()


# ---------------------------------------------------------
# SPECIAL DAYS TAB
# ---------------------------------------------------------
with tab4:
    st.header("🎉 Special Days")

    d = st.date_input("Select Date:")
    msg = st.text_input("What is special about this day?")

    if st.button("➕ Add Special Day"):
        add_day(str(d), msg)
        st.success("Special day added!")
        st.rerun()

    st.subheader("Saved Special Days:")
    for did, day, note in get_days():
        st.write(f"🎉 **{day}** — {note}")
        if st.button("🗑 Delete", key=f"day_{did}"):
            delete_day(did)
            st.rerun()


# ---------------------------------------------------------
# REMINDERS TAB
# ---------------------------------------------------------
with tab5:
    st.header("⏰ Today's Reminders")

    today = str(date.today())

    st.subheader("🎉 Special Days Today:")
    today_events = [d for d in get_days() if d[1] == today]

    if today_events:
        for _, _, note in today_events:
            st.success(f"🎉 {note}")
    else:
        st.info("No special days today.")

    st.subheader("📝 Pending Tasks:")
    all_tasks = get_tasks()

    if all_tasks:
        for _, t in all_tasks:
            st.warning("• " + t)
    else:
        st.success("No pending tasks!")


