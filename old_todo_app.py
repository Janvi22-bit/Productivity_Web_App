import streamlit as st

st.set_page_config(page_title="Productivity App", layout="wide")

# -------------------- SESSION STATE INITIALIZATION --------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "notes" not in st.session_state:
    st.session_state.notes = []

if "lessons" not in st.session_state:
    st.session_state.lessons = []

if "special_days" not in st.session_state:
    st.session_state.special_days = []


# -------------------- HEADER --------------------
st.title("📝 Productivity Web App")
st.subheader("To-Do List • Notes • Lessons • Special Days")


# -------------------- TABS --------------------
todo_tab, notes_tab, lessons_tab, days_tab = st.tabs(
    ["📋 To-Do List", "🗒 Notes", "📚 Lessons", "🎉 Special Days"]
)

# ----------------------------------------------------------------------
# 🟦 TO-DO LIST TAB
# ----------------------------------------------------------------------
with todo_tab:
    st.header("📋 To-Do List")

    new_task = st.text_input("Add a new task")
    if st.button("➕ Add Task"):
        if new_task:
            st.session_state.tasks.append(new_task)
            st.success(f"Task added: {new_task}")
        else:
            st.warning("Please enter a task.")

    st.write("### Your Tasks:")
    if st.session_state.tasks:
        for i, task in enumerate(st.session_state.tasks):
            col1, col2, col3 = st.columns([6, 1, 1])
