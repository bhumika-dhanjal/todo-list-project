
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="My To-Do List",
    page_icon="📝",
    layout="centered"
)

# Application heading
st.title("📝 My To-Do List")
st.write("Plan your day, one task at a time!")

# Initialize tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add a new task
st.subheader("Add a New Task")

new_task = st.text_input(
    "Enter your task",
    placeholder="e.g. Learn Python"
)

if st.button("➕ Add Task"):
    if new_task.strip():
        st.session_state.tasks.append({
            "task": new_task.strip(),
            "completed": False
        })
        st.rerun()
    else:
        st.warning("Please enter a task!")

st.divider()

# Display tasks
st.subheader("Your Tasks")

if not st.session_state.tasks:
    st.info("No tasks yet. Add your first task!")

else:
    for i, task in enumerate(st.session_state.tasks):

        col1, col2, col3 = st.columns([4, 1, 1])

        with col1:
            if task["completed"]:
                st.write("✅ ~~" + task["task"] + "~~")
            else:
                st.write("⬜ " + task["task"])

        with col2:
            if st.button("Done", key=f"done_{i}"):
                task["completed"] = not task["completed"]
                st.rerun()

        with col3:
            if st.button("Delete", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

# Task summary
total = len(st.session_state.tasks)
completed = sum(
    task["completed"] for task in st.session_state.tasks
)

st.divider()
st.subheader("Task Summary")

col1, col2 = st.columns(2)
col1.metric("Total Tasks", total)
col2.metric("Completed", completed)

# Clear all tasks
if st.session_state.tasks:
    if st.button("🗑️ Clear All Tasks"):
        st.session_state.tasks = []
        st.rerun()
