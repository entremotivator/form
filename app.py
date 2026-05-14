# =========================================================
# BLACK MEN'S WELLNESS DAY
# NATIONAL WELLNESS + EVENT MANAGEMENT PLATFORM
# FULL PREMIUM STREAMLIT EXPERIENCE
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="BLACK MENS WELLNESS DAY",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# BRAND COLORS
# =========================================================

PRIMARY_GREEN = "#0B6E4F"
SECONDARY_GREEN = "#25A55F"
DARK_BG = "#07140f"
CARD_BG = "#0d1f18"

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(f"""
<style>

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

.stApp {{
    background:
    linear-gradient(
        135deg,
        {DARK_BG},
        #0b1d17,
        #07140f
    );
    color: white;
}}

section[data-testid="stSidebar"] {{
    background: linear-gradient(
        180deg,
        #081610,
        #0d241b
    );
    border-right: 1px solid rgba(255,255,255,0.08);
}}

.hero-container {{
    background:
    linear-gradient(
        135deg,
        rgba(11,110,79,0.95),
        rgba(37,165,95,0.85)
    );

    padding: 55px;
    border-radius: 30px;
    margin-bottom: 25px;

    box-shadow:
    0 10px 40px rgba(0,0,0,0.4);

    border:
    1px solid rgba(255,255,255,0.08);
}}

.hero-title {{
    font-size: 72px;
    font-weight: 900;
    line-height: 1;
    color: white;
}}

.hero-subtitle {{
    font-size: 28px;
    color: rgba(255,255,255,0.95);
    margin-top: 15px;
}}

.hero-stat {{
    background: rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 20px;
    backdrop-filter: blur(8px);
}}

.stat-card {{
    background: {CARD_BG};
    border-radius: 22px;
    padding: 30px;
    border: 1px solid rgba(255,255,255,0.06);
    margin-bottom: 18px;
    transition: 0.3s;
}}

.stat-card:hover {{
    transform: translateY(-4px);
}}

.stat-number {{
    font-size: 52px;
    font-weight: 900;
    color: {SECONDARY_GREEN};
}}

.stat-label {{
    font-size: 16px;
    color: #d9d9d9;
}}

.section-card {{
    background: {CARD_BG};
    padding: 28px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 25px;
}}

.green-divider {{
    height: 4px;
    background:
    linear-gradient(
        to right,
        {PRIMARY_GREEN},
        {SECONDARY_GREEN},
        transparent
    );

    border-radius: 10px;
    margin-top: 15px;
    margin-bottom: 25px;
}}

h1,h2,h3,h4,h5 {{
    color: white !important;
}}

.stButton>button {{
    background:
    linear-gradient(
        135deg,
        {PRIMARY_GREEN},
        {SECONDARY_GREEN}
    );

    color: white;
    border-radius: 14px;
    border: none;
    font-weight: 700;
    padding: 12px 20px;
}}

div[data-testid="metric-container"] {{
    background: {CARD_BG};
    border-radius: 20px;
    padding: 15px;
    border: 1px solid rgba(255,255,255,0.05);
}}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🩺 BLACK MENS WELLNESS DAY")

page = st.sidebar.radio(
    "Platform Navigation",
    [
        "Executive Dashboard",
        "Volunteer Headquarters",
        "Medical Screening Center",
        "Health Analytics",
        "Barbers & Grooming",
        "Sports Ambassadors",
        "Entertainment Festival",
        "Vendor Marketplace",
        "Signs & Inventory",
        "Operations & Logistics",
        "Emergency Command",
        "Community Outreach",
        "Sponsors & Partners",
        "Wellness Education",
        "Mental Health Center"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("""
MISSION:
Transform Black men's health
through prevention, education,
community, and early detection.
""")

st.sidebar.info("""
10,000+ MEN SCREENED

85% HAD HIGH BLOOD PRESSURE

Many had no idea.
""")

# =========================================================
# EXECUTIVE DASHBOARD
# =========================================================

if page == "Executive Dashboard":

    st.markdown(f"""
    <div class="hero-container">

        <div class="hero-title">
        BLACK MENS<br>
        WELLNESS DAY
        </div>

        <div class="hero-subtitle">
        10,000 MEN SCREENED.<br>
        85% HAD HIGH BLOOD PRESSURE.
        </div>

        <br>

        <div class="hero-stat">

        <div style="font-size:22px;font-weight:700;">
        “It’s the most fun you’ll have at a doctor’s appointment.”
        </div>

        <br>

        <div style="font-size:18px;">
        Last year alone, over 85% of men screened had
        high blood pressure — many had no idea they were
        at risk.
        </div>

        <br>

        <div style="font-size:18px;">
        Know your numbers for survival,
        not just statistics.
        </div>

        </div>

    </div>
    """, unsafe_allow_html=True)

    # =====================================================
    # METRICS
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">10,482</div>
            <div class="stat-label">Men Registered</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">85%</div>
            <div class="stat-label">High Blood Pressure</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">1,420</div>
            <div class="stat-label">Free Haircuts</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">320</div>
            <div class="stat-label">Volunteers</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)

    left, right = st.columns([2,1])

    with left:

        st.markdown("""
        <div class="section-card">
        <h2>📍 National Wellness Mission</h2>

        <p style="font-size:18px;">
        BLACK MENS WELLNESS DAY is a national movement
        focused on changing the future of Black men's health.
        </p>

        <p style="font-size:17px;">
        The event combines:
        </p>

        <ul style="font-size:17px;">
            <li>Free health screenings</li>
            <li>Blood pressure checks</li>
            <li>Diabetes screenings</li>
            <li>Mental health support</li>
            <li>Fitness education</li>
            <li>Nutrition coaching</li>
            <li>Sports ambassadors</li>
            <li>Entertainment experiences</li>
            <li>Barber & grooming services</li>
            <li>Community empowerment</li>
        </ul>

        </div>
        """, unsafe_allow_html=True)

    with right:

        goals = pd.DataFrame({
            "Goal": [
                "Blood Pressure Screenings",
                "Diabetes Checks",
                "Mental Wellness Consultations",
                "Nutrition Coaching",
                "Fitness Programs",
                "Youth Outreach"
            ],
            "Target": [
                "10,000+",
                "6,000+",
                "2,500+",
                "5,000+",
                "5,000+",
                "3,000+"
            ]
        })

        st.markdown("""
        <div class="section-card">
        <h3>🎯 Wellness Goals</h3>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(goals, use_container_width=True)

    # =====================================================
    # GROWTH CHART
    # =====================================================

    st.subheader("📈 National Growth")

    yearly = pd.DataFrame({
        "Year": [2021,2022,2023,2024,2025,2026],
        "Men Screened": [1500,3200,5100,7400,9200,10482]
    })

    fig = px.line(
        yearly,
        x="Year",
        y="Men Screened",
        markers=True,
        title="Annual Growth In Men Screened"
    )

    fig.update_layout(
        paper_bgcolor=CARD_BG,
        plot_bgcolor=CARD_BG,
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# VOLUNTEER HQ
# =========================================================

elif page == "Volunteer Headquarters":

    st.title("🙌 Volunteer Headquarters")

    st.write("""
    Coordinate volunteers, shift assignments,
    team leadership, wellness support staff,
    logistics crews, registration teams,
    and community outreach leaders.
    """)

    volunteer_df = pd.DataFrame({
        "Volunteer": [
            "James Carter",
            "Marcus Lee",
            "Kevin Brooks",
            "Jordan Smith",
            "Anthony Hall",
            "Malik Brown",
            "Terrance Green",
            "Darius Moore"
        ],
        "Department": [
            "Medical",
            "Security",
            "Vendor Support",
            "Stage Crew",
            "Registration",
            "Barber Lounge",
            "Logistics",
            "Community Outreach"
        ],
        "Shift": [
            "8AM-12PM",
            "9AM-4PM",
            "10AM-5PM",
            "11AM-6PM",
            "8AM-2PM",
            "12PM-6PM",
            "7AM-1PM",
            "9AM-3PM"
        ],
        "Status": [
            "Checked In",
            "Checked In",
            "Assigned",
            "Pending",
            "Checked In",
            "Assigned",
            "Ready",
            "Checked In"
        ]
    })

    st.dataframe(volunteer_df, use_container_width=True)

    st.subheader("➕ Register New Volunteer")

    with st.form("volunteer_form"):

        col1, col2 = st.columns(2)

        with col1:
            v_name = st.text_input("Volunteer Name")
            v_phone = st.text_input("Phone")
            v_email = st.text_input("Email")

        with col2:
            dept = st.selectbox(
                "Department",
                [
                    "Medical",
                    "Security",
                    "Registration",
                    "Barber Lounge",
                    "Entertainment",
                    "Vendor Support",
                    "Community Outreach"
                ]
            )

            shift = st.selectbox(
                "Shift",
                [
                    "Morning",
                    "Afternoon",
                    "Evening",
                    "Full Day"
                ]
            )

        submitted = st.form_submit_button("Add Volunteer")

        if submitted:
            st.success(f"{v_name} added successfully.")

# =========================================================
# MEDICAL CENTER
# =========================================================

elif page == "Medical Screening Center":

    st.title("🩺 Medical Screening Center")

    with st.form("screening_form"):

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name")
            age = st.number_input("Age",18,100,35)
            phone = st.text_input("Phone Number")

        with col2:
            bp = st.selectbox(
                "Blood Pressure",
                [
                    "Normal",
                    "Elevated",
                    "Stage 1 Hypertension",
                    "Stage 2 Hypertension",
                    "Critical"
                ]
            )

            diabetes = st.selectbox(
                "Diabetes Risk",
                ["Low","Moderate","High"]
            )

            stress = st.selectbox(
                "Mental Stress Level",
                ["Low","Moderate","High"]
            )

        notes = st.text_area("Medical Notes")

        submit = st.form_submit_button("Complete Screening")

        if submit:
            st.success(f"{name} successfully screened.")

    st.subheader("📊 Screening Statistics")

    risk_df = pd.DataFrame({
        "Condition": [
            "High Blood Pressure",
            "Prediabetes",
            "Obesity",
            "High Stress",
            "No Primary Doctor"
        ],
        "Percent": [85,44,62,58,39]
    })

    fig = px.bar(
        risk_df,
        x="Condition",
        y="Percent",
        title="Top Community Health Risks"
    )

    fig.update_layout(
        paper_bgcolor=CARD_BG,
        plot_bgcolor=CARD_BG,
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# HEALTH ANALYTICS
# =========================================================

elif page == "Health Analytics":

    st.title("📊 Health Analytics")

    analytics = pd.DataFrame({
        "Category": [
            "Hypertension",
            "Stress",
            "Obesity",
            "Diabetes Risk",
            "Mental Health Risk"
        ],
        "Cases": [8500,5800,6200,4400,3100]
    })

    fig = px.pie(
        analytics,
        names="Category",
        values="Cases",
        title="Wellness Risk Distribution"
    )

    fig.update_layout(
        paper_bgcolor=CARD_BG,
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# BARBERS
# =========================================================

elif page == "Barbers & Grooming":

    st.title("💈 Barbers & Grooming Lounge")

    barber_df = pd.DataFrame({
        "Barber Shop": [
            "Fade Kings",
            "Elite Blendz",
            "Fresh Cuts ATL",
            "Royal Clippers",
            "Urban Grooming"
        ],
        "Barbers": [8,6,7,5,4],
        "Haircuts Completed": [320,280,410,190,175]
    })

    st.dataframe(barber_df, use_container_width=True)

# =========================================================
# SPORTS
# =========================================================

elif page == "Sports Ambassadors":

    st.title("🏀 Sports Ambassadors")

    athlete_df = pd.DataFrame({
        "Name": [
            "Marcus Reed",
            "Jamal Carter",
            "Darius Hall",
            "Coach Williams",
            "Malik Thompson"
        ],
        "Role": [
            "NBA Athlete",
            "NFL Athlete",
            "Fitness Coach",
            "Youth Mentor",
            "Mental Health Advocate"
        ],
        "Speaking Time": [
            "10AM",
            "11:30AM",
            "1PM",
            "2PM",
            "4PM"
        ]
    })

    st.dataframe(athlete_df, use_container_width=True)

# =========================================================
# ENTERTAINMENT
# =========================================================

elif page == "Entertainment Festival":

    st.title("🎵 Entertainment Festival")

    lineup = pd.DataFrame({
        "Time": [
            "9AM",
            "10:30AM",
            "12PM",
            "2PM",
            "4PM",
            "6PM"
        ],
        "Performance": [
            "DJ Opening",
            "Drumline Performance",
            "Comedy Show",
            "Live Band",
            "Hip-Hop Showcase",
            "Closing Celebration"
        ],
        "Stage": [
            "Main Stage",
            "Main Stage",
            "Arena",
            "Outdoor Stage",
            "Main Stage",
            "Festival Grounds"
        ]
    })

    st.dataframe(lineup, use_container_width=True)

# =========================================================
# VENDORS
# =========================================================

elif page == "Vendor Marketplace":

    st.title("🛍 Vendor Marketplace")

    vendor_df = pd.DataFrame({
        "Vendor": [
            "Healthy Bites",
            "Fresh Smoothies",
            "Urban Nutrition",
            "Wellness Essentials",
            "Fitness Gear Co"
        ],
        "Category": [
            "Food",
            "Drinks",
            "Nutrition",
            "Healthcare",
            "Fitness"
        ],
        "Booth": [
            "A-12",
            "B-8",
            "C-4",
            "D-10",
            "E-2"
        ]
    })

    st.dataframe(vendor_df, use_container_width=True)

# =========================================================
# INVENTORY
# =========================================================

elif page == "Signs & Inventory":

    st.title("🪧 Signs & Inventory")

    inventory = pd.DataFrame({
        "Item": [
            "Entrance Banners",
            "Directional Signs",
            "Volunteer Shirts",
            "Medical Kits",
            "Chairs",
            "Tables",
            "VIP Wristbands",
            "Water Stations"
        ],
        "Quantity": [10,45,320,95,800,120,500,40],
        "Status": [
            "Installed",
            "Ready",
            "Delivered",
            "Prepared",
            "Delivered",
            "Delivered",
            "Ready",
            "Installed"
        ]
    })

    st.dataframe(inventory, use_container_width=True)

# =========================================================
# OPERATIONS
# =========================================================

elif page == "Operations & Logistics":

    st.title("🚚 Operations & Logistics")

    logistics = pd.DataFrame({
        "Department": [
            "Security",
            "Medical",
            "Parking",
            "Transportation",
            "Cleanup",
            "Food Vendors"
        ],
        "Staff Assigned": [45,80,25,18,30,20],
        "Status": [
            "Ready",
            "Ready",
            "Ready",
            "Scheduled",
            "In Progress",
            "Confirmed"
        ]
    })

    st.dataframe(logistics, use_container_width=True)

# =========================================================
# EMERGENCY
# =========================================================

elif page == "Emergency Command":

    st.title("🚨 Emergency Command")

    st.error("Emergency Response Systems Active")

    emergency = pd.DataFrame({
        "Unit": [
            "EMS Team 1",
            "EMS Team 2",
            "Mental Health Response",
            "Security Command",
            "Fire Department"
        ],
        "Zone": [
            "North",
            "South",
            "Wellness Hall",
            "Main Stage",
            "Parking Area"
        ],
        "Status": [
            "Active",
            "Active",
            "Ready",
            "Ready",
            "Standby"
        ]
    })

    st.dataframe(emergency, use_container_width=True)

# =========================================================
# COMMUNITY
# =========================================================

elif page == "Community Outreach":

    st.title("🤝 Community Outreach")

    st.write("""
    Community outreach focuses on:
    - Youth engagement
    - Family wellness
    - Church partnerships
    - Local business involvement
    - Men's support groups
    - Preventive healthcare education
    """)

# =========================================================
# SPONSORS
# =========================================================

elif page == "Sponsors & Partners":

    st.title("🏢 Sponsors & Partners")

    sponsors = pd.DataFrame({
        "Organization": [
            "Health First Alliance",
            "Atlanta Wellness Group",
            "Urban Fitness Co",
            "Community Health Partners",
            "Mens Care Network"
        ],
        "Level": [
            "Platinum",
            "Gold",
            "Silver",
            "Gold",
            "Community"
        ]
    })

    st.dataframe(sponsors, use_container_width=True)

# =========================================================
# EDUCATION
# =========================================================

elif page == "Wellness Education":

    st.title("📚 Wellness Education")

    st.write("""
    Educational programs include:
    - Heart health workshops
    - Diabetes prevention
    - Nutrition planning
    - Fitness training
    - Stress management
    - Healthy lifestyle coaching
    """)

# =========================================================
# MENTAL HEALTH
# =========================================================

elif page == "Mental Health Center":

    st.title("🧠 Mental Health Center")

    st.write("""
    Mental wellness is health wellness.

    Services include:
    - Licensed counselors
    - Stress management
    - Trauma support
    - Men's group discussions
    - Family counseling
    - Emotional wellness coaching
    """)

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    f"BLACK MENS WELLNESS DAY • NATIONAL WELLNESS PLATFORM • {datetime.now().year}"
)
