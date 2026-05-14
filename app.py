# app.py
import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Black Mens Wellness Day",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================
st.markdown("""
<style>
.main {
    background-color: #0b0b0b;
    color: white;
}

.stApp {
    background: linear-gradient(to bottom right, #000000, #111111);
}

h1, h2, h3, h4 {
    color: #f5c542;
}

.metric-card {
    background: #161616;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #333;
    margin-bottom: 15px;
}

.hero-section {
    background: linear-gradient(135deg, #1a1a1a, #0f0f0f);
    padding: 40px;
    border-radius: 20px;
    border: 2px solid #f5c542;
    margin-bottom: 25px;
}

.sidebar .sidebar-content {
    background-color: #0f0f0f;
}

.stButton>button {
    background-color: #f5c542;
    color: black;
    border-radius: 12px;
    font-weight: bold;
    border: none;
}

.stDataFrame {
    background-color: white;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.title("🩺 Black Mens Wellness Day")
st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Dashboard",
        "Screening App",
        "Signs Inventory",
        "Barbers & Grooming",
        "Athletes & Ambassadors",
        "Entertainment Lineup",
        "Logistics",
        "Analytics",
    ]
)

# =========================================================
# HERO SECTION
# =========================================================
if page == "Dashboard":

    st.markdown("""
    <div class="hero-section">
        <h1>BLACK MEN'S WELLNESS DAY</h1>
        <h2>10,000 MEN SCREENED.</h2>
        <h2>85% HAD HIGH BLOOD PRESSURE.</h2>
        <p style='font-size:20px;'>
        “It’s the most fun you’ll have at a doctor’s appointment!”
        </p>
        <p style='font-size:18px;'>
        Last year alone, over 85% of men screened had high blood pressure,
        and many had no idea.
        </p>
        <p style='font-size:18px; color:#f5c542;'>
        Know your numbers for survival, not just statistics.
        It's time to manage our health.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Men Registered", "10,482", "+18%")

    with col2:
        st.metric("High Blood Pressure", "85%", "+6%")

    with col3:
        st.metric("Free Haircuts", "1,420")

    with col4:
        st.metric("Health Screenings", "9,872")

    st.divider()

    st.subheader("📍 Event Mission")

    st.write("""
    Black Men’s Wellness Day is more than an event —
    it’s a movement focused on saving lives, educating families,
    and creating a culture of wellness in our communities.

    We combine:
    - Health screenings
    - Sports ambassadors
    - Entertainment
    - Brotherhood
    - Grooming services
    - Community resources
    - Mental health awareness
    - Nutrition & fitness education
    """)

    st.subheader("🎯 Core Goals")

    goals = pd.DataFrame({
        "Goal": [
            "Blood Pressure Awareness",
            "Diabetes Screenings",
            "Mental Health Support",
            "Fitness & Nutrition",
            "Community Engagement",
            "Preventive Care"
        ],
        "Target": [
            "10,000+ Men",
            "5,000+ Men",
            "2,000+ Men",
            "Daily Workshops",
            "100+ Partners",
            "Year-Round Programs"
        ]
    })

    st.dataframe(goals, use_container_width=True)

# =========================================================
# SCREENING APP
# =========================================================
elif page == "Screening App":

    st.title("🩺 Health Screening Registration")

    with st.form("screening_form"):

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name")
            age = st.number_input("Age", 18, 100, 30)
            phone = st.text_input("Phone Number")
            email = st.text_input("Email")

        with col2:
            bp = st.selectbox(
                "Blood Pressure Status",
                [
                    "Unknown",
                    "Normal",
                    "Elevated",
                    "High Stage 1",
                    "High Stage 2"
                ]
            )

            diabetes = st.selectbox(
                "Diabetes Risk",
                [
                    "Low",
                    "Moderate",
                    "High"
                ]
            )

            mental_health = st.selectbox(
                "Mental Wellness Check",
                [
                    "Good",
                    "Needs Support",
                    "Request Counseling"
                ]
            )

        notes = st.text_area("Additional Notes")

        submitted = st.form_submit_button("Submit Screening")

        if submitted:
            st.success(f"{name} successfully registered for wellness screening!")

# =========================================================
# SIGNS INVENTORY
# =========================================================
elif page == "Signs Inventory":

    st.title("🪧 Signs Inventory Management")

    inventory = pd.DataFrame({
        "Sign": [
            "Main Entrance Banner",
            "Blood Pressure Station",
            "Mental Health Booth",
            "Fitness Zone",
            "VIP Athlete Lounge",
            "Stage Direction Sign",
            "Barber Area",
            "Emergency Exit"
        ],
        "Quantity": [5, 12, 8, 10, 4, 6, 5, 15],
        "Status": [
            "Ready",
            "Ready",
            "Printing",
            "Ready",
            "Installed",
            "Ready",
            "Printing",
            "Ready"
        ]
    })

    st.dataframe(inventory, use_container_width=True)

    st.subheader("➕ Add New Sign")

    col1, col2, col3 = st.columns(3)

    with col1:
        sign_name = st.text_input("Sign Name")

    with col2:
        sign_qty = st.number_input("Quantity", 1, 100, 1)

    with col3:
        sign_status = st.selectbox(
            "Status",
            ["Ready", "Printing", "Installed"]
        )

    if st.button("Add Sign"):
        st.success("New sign added to inventory!")

# =========================================================
# BARBERS
# =========================================================
elif page == "Barbers & Grooming":

    st.title("💈 Barbers & Free Haircuts")

    st.write("""
    Community barbers provide free haircuts and grooming
    while men wait for screenings and consultations.
    """)

    barber_data = pd.DataFrame({
        "Barber Shop": [
            "Fade Kings",
            "Elite Cuts",
            "Atlanta Blendz",
            "Royal Clippers",
            "Fresh Linez"
        ],
        "Barbers": [8, 5, 6, 4, 7],
        "Haircuts Completed": [320, 240, 275, 160, 310]
    })

    st.dataframe(barber_data, use_container_width=True)

    fig = px.bar(
        barber_data,
        x="Barber Shop",
        y="Haircuts Completed",
        title="Haircuts Completed"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# AMBASSADORS
# =========================================================
elif page == "Athletes & Ambassadors":

    st.title("🏀 Athletes & Community Ambassadors")

    ambassadors = pd.DataFrame({
        "Name": [
            "Marcus Reed",
            "Jamal Thompson",
            "Coach Williams",
            "Darius Hall",
            "Malik Carter"
        ],
        "Role": [
            "NBA Athlete",
            "NFL Athlete",
            "Community Coach",
            "Fitness Trainer",
            "Mental Health Advocate"
        ],
        "Speaking Time": [
            "10:00 AM",
            "11:30 AM",
            "1:00 PM",
            "2:00 PM",
            "3:30 PM"
        ]
    })

    st.dataframe(ambassadors, use_container_width=True)

    st.subheader("🎤 Ambassador Goals")

    st.write("""
    - Encourage annual health screenings
    - Normalize mental health conversations
    - Promote fitness and nutrition
    - Inspire young Black men
    - Build stronger families and communities
    """)

# =========================================================
# ENTERTAINMENT
# =========================================================
elif page == "Entertainment Lineup":

    st.title("🎵 Entertainment Lineup")

    lineup = pd.DataFrame({
        "Time": [
            "9:00 AM",
            "10:30 AM",
            "12:00 PM",
            "1:30 PM",
            "3:00 PM",
            "5:00 PM"
        ],
        "Performance": [
            "DJ Kickoff",
            "Live Drumline",
            "Fitness Showcase",
            "Comedy Host",
            "Hip-Hop Performance",
            "Closing Celebration"
        ],
        "Stage": [
            "Main Stage",
            "Outdoor Arena",
            "Fitness Zone",
            "Main Stage",
            "Main Stage",
            "Main Stage"
        ]
    })

    st.dataframe(lineup, use_container_width=True)

    st.subheader("🔥 Event Experience")

    st.write("""
    This event blends health awareness with:
    - Live music
    - Sports culture
    - Brotherhood
    - Food vendors
    - Family activities
    - Community celebration
    """)

# =========================================================
# LOGISTICS
# =========================================================
elif page == "Logistics":

    st.title("🚚 Event Logistics")

    logistics = pd.DataFrame({
        "Department": [
            "Security",
            "Medical Staff",
            "Volunteers",
            "Parking",
            "Setup Crew",
            "Food Vendors",
            "Cleanup Team"
        ],
        "Assigned": [
            45,
            80,
            120,
            25,
            60,
            30,
            35
        ],
        "Status": [
            "Ready",
            "Ready",
            "Recruiting",
            "Ready",
            "In Progress",
            "Confirmed",
            "Ready"
        ]
    })

    st.dataframe(logistics, use_container_width=True)

    st.subheader("📍 Event Zones")

    st.write("""
    - Main Stage
    - Wellness Screening Area
    - Blood Pressure Stations
    - Fitness Arena
    - VIP Athlete Lounge
    - Barber & Grooming Area
    - Vendor Marketplace
    - Kids & Family Zone
    """)

# =========================================================
# ANALYTICS
# =========================================================
elif page == "Analytics":

    st.title("📊 Wellness Analytics")

    analytics_df = pd.DataFrame({
        "Condition": [
            "High Blood Pressure",
            "Diabetes Risk",
            "Obesity",
            "Stress/Mental Health",
            "No Primary Doctor"
        ],
        "Percentage": [85, 48, 62, 57, 41]
    })

    fig = px.pie(
        analytics_df,
        names="Condition",
        values="Percentage",
        title="Health Risk Breakdown"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📈 Impact Summary")

    st.write("""
    Black Men’s Wellness Day continues to transform communities by:
    - Detecting silent health risks early
    - Connecting men to healthcare providers
    - Increasing awareness around hypertension
    - Creating safe spaces for health conversations
    - Making wellness accessible and engaging
    """)

    trend_data = pd.DataFrame({
        "Year": [2022, 2023, 2024, 2025, 2026],
        "Men Screened": [2200, 4100, 6500, 8700, 10482]
    })

    line_fig = px.line(
        trend_data,
        x="Year",
        y="Men Screened",
        markers=True,
        title="Annual Growth in Men Screened"
    )

    st.plotly_chart(line_fig, use_container_width=True)

# =========================================================
# FOOTER
# =========================================================
st.divider()

st.caption(
    f"Black Men's Wellness Day Dashboard • {datetime.now().strftime('%Y')}"
)
