import streamlit as st
import datetime
import random

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #d8e4bc;
        color: black;
    }
    
    [data-testid="stSidebar"] .stButton > button {
        background-color: #abc090;
        color: black;
        border-radius: 8px;
        border: none;
        font-weight: bold;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #728c69;
        color: #d8e4bc;
    }

    </style>
    """,
    unsafe_allow_html=True
)

if "study_plans" not in st.session_state:
    st.session_state.study_plans = []

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = ""

if "users" not in st.session_state:
    st.session_state.users = {}

# LOGIN/SIGNUP
if not st.session_state.logged_in:
    st.title("StudyZen 🌿")
    st.write("Find your focus. Balance study and rest.")

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        st.header("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        remember = st.checkbox("Remember me")

        if st.button("Login"):
            if username in st.session_state.users and st.session_state.users[username] == password:
                st.session_state.logged_in = True
                st.session_state.user = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tab2:
        st.header("Create Account")
        new_user = st.text_input("Create Username")
        new_pass = st.text_input("Create Password", type="password")
        age = st.number_input("Age", 10, 60)
        experience = st.radio("How often do you study?", ["Daily", "Sometimes", "Rarely"])

        if st.button("Sign Up"):
            if new_user == "" or new_pass == "":
                st.error("Please enter a username and password.")
            elif new_user in st.session_state.users:
                st.error("Username already exists.")
            else:
                st.session_state.users[new_user] = new_pass
                st.success("Account successfully created! You can now login.")

# MAIN
else:
    st.title("StudyZen 🌿")
    st.sidebar.write(f"**Logged in as:** {st.session_state.user}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    page = st.sidebar.radio("Go to", ["Home", "Study Planner", "Break Suggestion", "Feedback", "About"])
    tips = [
            "Study in 25 minute sessions and take short breaks.",
            "Remove phone distractions while studying.",
            "Drink water to stay focused.",
            "Review notes after each study session.",
            "Teach someone else what you learned."
        ]

    # HOME
    if page == "Home":
        st.header(f"Welcome, {st.session_state.user}! 👋")
        st.write("A simple productivity tool to help students plan study sessions and maintain healthy study habits.")
        st.subheader("Today's Study Tip")

        if "study_tip" not in st.session_state:
            st.session_state.study_tip = random.choice(tips)
        
        st.info(st.session_state.study_tip)

        with st.expander("Why is this study tip useful?"):
            st.write("Following good study habits can improve focus, retention, and productivity.")
        
        if st.session_state.study_plans:
            st.subheader("Your Study Plans")
            for i, plan in enumerate(st.session_state.study_plans, 1):
                status = plan.get("status", "active")
            
                st.markdown(
                    f"""
                    <div style='background-color:{plan.get('theme_color', '#ddd')}; color:white; padding:15px; border-radius:8px;'>
                        <h4>Plan {i} ({status.capitalize()})</h4>
                        <b>Subject:</b> {plan['subject']}<br>
                        <b>Study Date:</b> {plan['study_date']}<br>
                        <b>Study Hours:</b> {plan['study_hours']}<br>
                        <b>Difficulty:</b> {plan['difficulty']}<br>
                        <b>Methods:</b> {', '.join(plan['methods'])}<br>
                        <b>Notes:</b> {plan['notes']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.progress(plan["study_hours"] / 8)

                col1, col2 = st.columns(2)
                
                if col1.button("Mark Done", key=f"done_{i}"):
                    plan["status"] = "done"
                    st.rerun()

                if col2.button("Delete", key=f"delete_{i}"):
                    st.session_state.study_plans.pop(i-1)
                    st.rerun()
        else:
            st.info("No study plans yet. Create one in the Study Planner!")

        total_hours = sum(plan["study_hours"] for plan in st.session_state.study_plans)
        st.metric("Total Planned Study Hours", total_hours)
        
    # STUDY PLANNER
    elif page == "Study Planner":
        st.header("Plan Your Study Session")
        subject = st.selectbox("What subject are you studying?", ["Math", "Science", "Programming", "English", "History", "Other" ])
        if subject == "Other":
            subject = st.text_input("Enter subject: ")
        study_date = st.date_input("Study Date", datetime.date.today())
        study_hours = st.slider("How many hours will you study?", 1, 8)
        difficulty = st.radio("Difficulty Level", ["Easy", "Medium", "Hard"])
        study_method = st.multiselect("Study Methods", ["Reading", "Practice Problems", "Watching Videos", "Group Study"])
        notes = st.text_area("Study Notes")
        theme_color = st.color_picker("Pick a study theme color")

        if st.button("Save Study Plan"):
            plan = {
                "subject": subject,
                "study_date": study_date,
                "study_hours": study_hours,
                "difficulty": difficulty,
                "methods": study_method,
                "notes": notes,
                "theme_color": theme_color,
                "status": "active"
            }
            st.session_state.study_plans.append(plan)
            st.toast("Study plan saved successfully!")
        
            st.success("Study Plan Saved!")
            st.subheader("Your Study Plan")
            st.write("Subject:", subject)
            st.write("Study Date:", study_date)
            st.write("Study Hours:", study_hours)
            st.write("Difficulty:", difficulty)
            st.write("Methods:", ", ".join(study_method))
            st.progress(study_hours / 8)

            if study_hours >= 6:
                st.success("Great dedication today!")
                st.balloons()
            elif study_hours >= 3:
                st.info("Good progress. Keep going!")
            else:
                st.warning("Try studying a little longer next time.")

    # BREAK SUGGESTION
    elif page == "Break Suggestion":
        st.header("Break Recommendation")
        energy = st.select_slider("Your energy level", options=["Very Tired", "Tired", "Okay", "Energetic"])
        sleep = st.number_input("Sleep hours last night", 0, 15)
        water = st.slider("Glasses of water today", 0, 15)
        exercise = st.checkbox("Did you exercise today?")
        break_type = st.selectbox("Preferred break activity", ["Stretching", "Walking", "Listening to music", "Watching movie", "Short nap"])
        mood = st.radio("Current Mood", ["Happy", "Neutral", "Sad", "Stressed"])

        if st.button("Get Break Suggestion"):
            if sleep < 5:
                recommendation = "Take a **20 minute rest or short nap 😴**"
            elif water < 3:
                recommendation = "Drink a glass of water and relax 💧"
            elif not exercise:
                recommendation = "Do **10 minutes of stretching 🧘**"
            else:
                recommendation = f"Take a **15 minute break** and try: {break_type}"

            st.success("Recommendation Ready!")
            st.subheader("Suggested Break")
            st.write(recommendation)
            st.metric("Sleep Hours", sleep)
            st.metric("Water Intake", water)
            st.metric("Mood", mood)

    # FEEDBACK
    elif page == "Feedback":
        st.header("App Feedback")
        rating = st.slider("Rate this app", 1, 5)
        comment = st.text_area("Write your feedback")
        suggestion_file = st.file_uploader("Upload suggestion screenshot")
        recommend = st.radio("Would you recommend this app?", ["Yes", "Maybe", "No"])
        improvement = st.text_input("Improvements you'd like to see")

        if st.button("Submit Feedback"):
            st.success("Thank you for your feedback!")

    # ABOUT
    elif page == "About":
        st.header("About This App")
        st.write("""
        **What the StudyZen Does** 
                  
        **StudyZen** is a simple app designed to help students organize and manage their study sessions.
        Users can plan how many hours they want to study, choose their preferred study methods, and keep track of their study plans. 
        The app also provides break suggestions based on the condition of users. This would help them decide when and how to take a break.
        Students can easily view their study plans, mark them as completed, or delete them if they are no longer needed.

        **Target Users**  
                 
        This app is designed for students who want to improve their study habits and stay focused while studying.

        **The app collects the following inputs from users:**
        - Username and password (for login)
        - Study subject  
        - Study date  
        - Study hours  
        - Difficulty level  
        - Study methods  
        - Energy level, Sleep hours, Water intake, and Mood
        - Personal notes
        - User feedback  

        **Based on the inputs, the app displays:**
        - Study session summary  
        - Study progress bar  
        - Break activities recommendation
        - Wellness metrics such as sleep and water intake  
        - Feedback confirmation messages  
                 
        **Additional UI Components Used**
        - st.metric() Displays dashboard-style metrics such as the total planned study hours.
        - st.toast() Shows popup notifications when actions like saving a study plan are completed.
        - st.expander() Allows extra information to be hidden or expanded to keep the interface clean.
        - st.balloons() Displays a celebration animation when users schedule long study sessions, encouraging productivity.
                 
        
        """)
