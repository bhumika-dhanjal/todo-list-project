
import streamlit as st

st.set_page_config(page_title="My To-Do List")

st.title("My To-Do List")
# st.write("Manage your daily tasks!")
st.write("Plan your day, one task at a time!")
if "tasks" not in st.session_state:
    st.session_state.tasks = []

new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip():
        st.session_state.tasks.append({
            "task": new_task,
            "completed": False
        })

st.subheader("Your Tasks")

for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(
            ("✅ " if task["completed"] else "⬜ ")
            + task["task"]
        )

    with col2:
        if st.button("Done", key=f"done_{i}"):
            task["completed"] = not task["completed"]
            st.rerun()

if st.button("Clear All Tasks"):
    st.session_state.tasks = []
    st.rerun()
