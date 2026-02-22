"""Streamlit web app for the Agentic AI Personalized Assistant."""

from __future__ import annotations

import datetime as dt

import streamlit as st

from database import init_db
from email_agent import EmailAgent
from reminder_agent import ReminderAgent
from task_manager import TaskManager


st.set_page_config(page_title="Agentic AI Assistant", page_icon="🤖", layout="wide")

init_db()

if "task_manager" not in st.session_state:
    st.session_state.task_manager = TaskManager()
if "email_agent" not in st.session_state:
    st.session_state.email_agent = EmailAgent()
if "reminder_agent" not in st.session_state:
    st.session_state.reminder_agent = ReminderAgent(st.session_state.task_manager)
if "reminder_started" not in st.session_state:
    st.session_state.reminder_started = False


task_manager: TaskManager = st.session_state.task_manager
email_agent: EmailAgent = st.session_state.email_agent
reminder_agent: ReminderAgent = st.session_state.reminder_agent

st.title("🤖 Agentic AI Personalized Assistant")
st.caption(
    "Important email detection + task management + automated reminders (every minute)."
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("1) Important Email Detection")
    st.write("Checks sender, keywords, and unread status.")
    if st.button("Check Important Emails", use_container_width=True):
        emails = email_agent.fetch_emails()
        important = email_agent.identify_important(emails)
        if not important:
            st.info("No important emails found.")
        else:
            st.success(f"{len(important)} important email(s) detected")
            for msg in important:
                st.warning(f"📩 {msg.subject} — {msg.sender}")

with col2:
    st.subheader("2) Add Task")
    with st.form("add_task_form", clear_on_submit=True):
        title = st.text_input("Title", placeholder="Project Demo")
        task_date = st.date_input("Date", value=dt.date.today())
        task_time = st.time_input("Time", value=dt.time(hour=9, minute=0))
        priority = st.selectbox("Priority", ["High", "Medium", "Low"], index=1)
        submitted = st.form_submit_button("Add Task", use_container_width=True)

        if submitted:
            if not title.strip():
                st.error("Please enter a task title.")
            else:
                task_id = task_manager.add_task(
                    title=title.strip(),
                    task_date=task_date.isoformat(),
                    task_time=task_time.strftime("%H:%M"),
                    priority=priority,
                )
                st.success(f"Task added successfully with ID #{task_id}")

st.divider()
st.subheader("3) Task Display")
grouped_tasks = task_manager.get_today_and_upcoming()

left, right = st.columns(2)
with left:
    st.markdown("### Today's Tasks")
    st.dataframe(grouped_tasks["today"], use_container_width=True)
with right:
    st.markdown("### Upcoming Tasks")
    st.dataframe(grouped_tasks["upcoming"], use_container_width=True)

st.divider()
st.subheader("4) Automated Reminders")
st.write("Start reminder agent to check due tasks every minute in the background.")

c1, c2, c3 = st.columns([1, 1, 2])
with c1:
    if st.button("Start Reminders", use_container_width=True):
        if not st.session_state.reminder_started:
            reminder_agent.start()
            st.session_state.reminder_started = True
            st.success("Reminder agent started.")
        else:
            st.info("Reminder agent already running.")
with c2:
    if st.button("Stop Reminders", use_container_width=True):
        reminder_agent.stop()
        st.session_state.reminder_started = False
        st.success("Reminder agent stopped.")
with c3:
    status = "🟢 Running" if st.session_state.reminder_started else "🔴 Stopped"
    st.markdown(f"**Status:** {status}")

if st.button("Check Reminders Now", use_container_width=True):
    reminder_agent.check_reminders()
    st.info("Reminder check completed. Due tasks were marked as reminded.")
