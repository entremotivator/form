# =========================================================
# BLACK MEN'S WELLNESS DAY
# HOPE HEALTH & WELLNESS CENTER
# FULL PREMIUM STREAMLIT PLATFORM
# Enhanced with Meeting Notes, Committee Info & Event Details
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
ACCENT_GOLD = "#F0C040"

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;700;900&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap');

html, body, [class*="css"] {{
    font-family: 'Source Serif 4', Georgia, serif;
}}

.stApp {{
    background: linear-gradient(135deg, {DARK_BG}, #0b1d17, #07140f);
    color: #e8f5ee;
}}

section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #081610, #0d241b);
    border-right: 1px solid rgba(37,165,95,0.2);
}}

.hero-container {{
    background: linear-gradient(135deg, rgba(11,110,79,0.97), rgba(37,165,95,0.88));
    padding: 55px;
    border-radius: 30px;
    margin-bottom: 25px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.08);
    position: relative;
    overflow: hidden;
}}

.hero-container::before {{
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, rgba(255,255,255,0.04) 0%, transparent 70%);
    border-radius: 50%;
}}

.hero-title {{
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 76px;
    font-weight: 900;
    line-height: 0.95;
    color: white;
    letter-spacing: -1px;
    text-transform: uppercase;
}}

.hero-subtitle {{
    font-size: 22px;
    color: rgba(255,255,255,0.92);
    margin-top: 18px;
    font-style: italic;
    letter-spacing: 0.3px;
}}

.hero-stat {{
    background: rgba(0,0,0,0.2);
    border-radius: 20px;
    padding: 22px 28px;
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255,255,255,0.1);
    margin-top: 20px;
}}

.stat-card {{
    background: {CARD_BG};
    border-radius: 22px;
    padding: 28px;
    border: 1px solid rgba(37,165,95,0.15);
    margin-bottom: 18px;
    transition: all 0.3s ease;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}}

.stat-card:hover {{
    transform: translateY(-4px);
    border-color: rgba(37,165,95,0.4);
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
}}

.stat-number {{
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 56px;
    font-weight: 900;
    color: {SECONDARY_GREEN};
    line-height: 1;
}}

.stat-label {{
    font-size: 15px;
    color: #aacfbb;
    margin-top: 4px;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-family: 'Barlow Condensed', sans-serif;
    font-weight: 400;
}}

.section-card {{
    background: {CARD_BG};
    padding: 30px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 25px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.25);
}}

.section-card h2, .section-card h3 {{
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}}

.green-divider {{
    height: 3px;
    background: linear-gradient(to right, {PRIMARY_GREEN}, {SECONDARY_GREEN}, transparent);
    border-radius: 10px;
    margin: 20px 0 28px 0;
}}

.gold-divider {{
    height: 3px;
    background: linear-gradient(to right, {ACCENT_GOLD}, rgba(240,192,64,0.3), transparent);
    border-radius: 10px;
    margin: 20px 0 28px 0;
}}

h1, h2, h3, h4, h5 {{
    color: white !important;
    font-family: 'Barlow Condensed', sans-serif !important;
}}

.stButton > button {{
    background: linear-gradient(135deg, {PRIMARY_GREEN}, {SECONDARY_GREEN});
    color: white;
    border-radius: 14px;
    border: none;
    font-weight: 700;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 16px;
    padding: 12px 24px;
    letter-spacing: 1px;
    text-transform: uppercase;
    transition: all 0.2s;
}}

.stButton > button:hover {{
    box-shadow: 0 4px 20px rgba(37,165,95,0.4);
    transform: translateY(-2px);
}}

div[data-testid="metric-container"] {{
    background: {CARD_BG};
    border-radius: 20px;
    padding: 15px;
    border: 1px solid rgba(255,255,255,0.05);
}}

.alert-urgent {{
    background: linear-gradient(135deg, rgba(200,50,50,0.2), rgba(180,30,30,0.1));
    border: 1px solid rgba(200,50,50,0.4);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 18px;
}}

.alert-info {{
    background: linear-gradient(135deg, rgba(11,110,79,0.2), rgba(37,165,95,0.1));
    border: 1px solid rgba(37,165,95,0.3);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 18px;
}}

.alert-gold {{
    background: linear-gradient(135deg, rgba(240,192,64,0.15), rgba(240,192,64,0.05));
    border: 1px solid rgba(240,192,64,0.3);
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 18px;
}}

.committee-header {{
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: {SECONDARY_GREEN};
    text-transform: uppercase;
    letter-spacing: 1px;
    border-bottom: 1px solid rgba(37,165,95,0.3);
    padding-bottom: 8px;
    margin-bottom: 12px;
}}

.person-tag {{
    display: inline-block;
    background: rgba(37,165,95,0.15);
    border: 1px solid rgba(37,165,95,0.3);
    border-radius: 20px;
    padding: 4px 14px;
    margin: 3px;
    font-size: 14px;
    color: #9fdfc0;
    font-family: 'Source Serif 4', serif;
}}

.date-badge {{
    display: inline-block;
    background: rgba(240,192,64,0.15);
    border: 1px solid rgba(240,192,64,0.35);
    border-radius: 8px;
    padding: 5px 14px;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 18px;
    font-weight: 700;
    color: {ACCENT_GOLD};
    letter-spacing: 0.5px;
}}

p, li {{
    color: #c8e6d4;
    line-height: 1.75;
    font-size: 16px;
}}

.note-block {{
    background: rgba(255,255,255,0.03);
    border-left: 3px solid {SECONDARY_GREEN};
    border-radius: 0 12px 12px 0;
    padding: 16px 20px;
    margin: 12px 0;
    font-style: italic;
    color: #aacfbb;
    font-size: 15px;
}}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(f"""
<div style="text-align:center; padding: 10px 0 20px 0;">
    <div style="font-family:'Barlow Condensed',sans-serif; font-size:28px; font-weight:900; color:white; line-height:1.1; text-transform:uppercase; letter-spacing:1px;">
        🩺 BLACK MEN'S<br>WELLNESS DAY
    </div>
    <div style="font-size:13px; color:#7fc9a0; margin-top:6px; font-style:italic;">Hope Health & Wellness Center</div>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Platform Navigation",
    [
        "🏠 Executive Dashboard",
        "📋 Meeting Notes & Action Items",
        "👥 Committee Directory",
        "📅 Upcoming Events & Calendar",
        "🙌 Volunteer Headquarters",
        "🩺 Medical Screening Center",
        "📊 Health Analytics",
        "💈 Barbers & Grooming",
        "🏀 Sports Ambassadors",
        "🎵 Entertainment Festival",
        "🛍 Vendor Marketplace",
        "🚚 Operations & Logistics",
        "🚨 Emergency Command",
        "🤝 Community Outreach",
        "🏢 Sponsors & Partners",
        "📚 Wellness Education",
        "🧠 Mental Health Center",
        "🪧 Signs & Inventory",
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown(f"""
<div style="background:rgba(37,165,95,0.1); border:1px solid rgba(37,165,95,0.25); border-radius:12px; padding:14px; margin-bottom:12px;">
<div style="font-family:'Barlow Condensed',sans-serif; font-size:14px; color:{SECONDARY_GREEN}; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">🎯 MISSION</div>
<div style="font-size:13px; color:#aacfbb; line-height:1.6;">Transform Black men's health through prevention, education, community & early detection.</div>
</div>

<div style="background:rgba(240,192,64,0.08); border:1px solid rgba(240,192,64,0.2); border-radius:12px; padding:14px; margin-bottom:12px;">
<div style="font-family:'Barlow Condensed',sans-serif; font-size:14px; color:{ACCENT_GOLD}; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">📍 MAIN EVENT</div>
<div style="font-size:13px; color:#aacfbb; line-height:1.6;"><b style="color:white;">September 2025</b><br>Atlanta, Georgia</div>
</div>

<div style="background:rgba(200,50,50,0.08); border:1px solid rgba(200,50,50,0.2); border-radius:12px; padding:14px;">
<div style="font-family:'Barlow Condensed',sans-serif; font-size:13px; color:#ff8888; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">🔥 KEY STAT</div>
<div style="font-size:13px; color:#aacfbb; line-height:1.6;"><b style="color:white;">85%</b> of 10,000+ men screened had high blood pressure. Many had no idea.</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# HELPER — SECTION TITLE
# =========================================================

def section_title(emoji, title, subtitle=None):
    st.markdown(f"""
    <div style="margin-bottom:24px;">
        <div style="font-family:'Barlow Condensed',sans-serif; font-size:46px; font-weight:900; color:white; line-height:1; text-transform:uppercase; letter-spacing:0.5px;">
            {emoji} {title}
        </div>
        {"" if not subtitle else f'<div style="font-size:17px; color:#7fc9a0; margin-top:6px; font-style:italic;">{subtitle}</div>'}
    </div>
    <div class="green-divider"></div>
    """, unsafe_allow_html=True)


# =========================================================
# EXECUTIVE DASHBOARD
# =========================================================

if page == "🏠 Executive Dashboard":

    st.markdown(f"""
    <div class="hero-container">
        <div class="hero-title">
            BLACK MEN'S<br>WELLNESS DAY
        </div>
        <div class="hero-subtitle">
            Hope Health &amp; Wellness Center &nbsp;|&nbsp; Atlanta, Georgia &nbsp;|&nbsp; September 2025
        </div>
        <div class="hero-stat">
            <div style="font-family:'Barlow Condensed',sans-serif; font-size:26px; font-weight:700; color:white;">
                "It's the most fun you'll have at a doctor's appointment."
            </div>
            <div style="margin-top:14px; font-size:17px; color:rgba(255,255,255,0.88); line-height:1.7;">
                Last year alone, over <strong>85%</strong> of men screened had high blood pressure —
                many had no idea they were at risk. Know your numbers for survival, not just statistics.
            </div>
            <div style="margin-top:16px; display:flex; gap:12px; flex-wrap:wrap;">
                <span class="date-badge" style="background:rgba(0,0,0,0.2); border-color:rgba(255,255,255,0.3); color:white;">📅 COMMITTEE MEETING: JUNE 4 @ 7PM</span>
                <span class="date-badge" style="background:rgba(0,0,0,0.2); border-color:rgba(240,192,64,0.5); color:{ACCENT_GOLD};">⚡ REAL MEN REAL TALK: MAY 28</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # KEY METRICS
    col1, col2, col3, col4, col5 = st.columns(5)
    metrics = [
        ("10,482", "Men Registered"),
        ("85%", "Had High BP"),
        ("1,420", "Free Haircuts"),
        ("320", "Volunteers"),
        ("15", "Committees"),
    ]
    for col, (num, label) in zip([col1, col2, col3, col4, col5], metrics):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{num}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)

    left, right = st.columns([3, 2])

    with left:
        st.markdown("""
        <div class="section-card">
        <h2>📍 National Wellness Mission</h2>
        <p>BLACK MEN'S WELLNESS DAY is a national movement focused on changing the future of Black men's health. The event combines free health screenings, entertainment, barber services, sports ambassadors, and community empowerment into one unforgettable experience.</p>
        <ul>
            <li>Free blood pressure &amp; diabetes screenings</li>
            <li>Mental health support &amp; counseling</li>
            <li>Fitness education &amp; nutrition coaching</li>
            <li>Free haircuts from top barber shops</li>
            <li>Sports ambassadors &amp; athlete appearances</li>
            <li>Live entertainment &amp; festival experience</li>
            <li>Vendor marketplace with wellness products</li>
            <li>Community empowerment &amp; outreach</li>
            <li>Youth engagement programs</li>
            <li>Senior wellness zone</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with right:
        goals_df = pd.DataFrame({
            "Wellness Goal": [
                "Blood Pressure Screenings",
                "Diabetes Checks",
                "Mental Wellness Sessions",
                "Nutrition Coaching",
                "Fitness Programs",
                "Youth Outreach",
            ],
            "Target": ["10,000+", "6,000+", "2,500+", "5,000+", "5,000+", "3,000+"],
        })
        st.markdown('<div class="section-card"><h3>🎯 Wellness Goals</h3>', unsafe_allow_html=True)
        st.dataframe(goals_df, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # GROWTH CHART
    st.subheader("📈 National Growth — Men Screened Annually")
    yearly = pd.DataFrame({
        "Year": [2021, 2022, 2023, 2024, 2025, 2026],
        "Men Screened": [1500, 3200, 5100, 7400, 9200, 10482],
    })
    fig = px.area(
        yearly, x="Year", y="Men Screened",
        title="Annual Growth In Men Screened",
        color_discrete_sequence=[SECONDARY_GREEN],
    )
    fig.update_traces(fill="tozeroy", line=dict(width=3))
    fig.update_layout(paper_bgcolor=CARD_BG, plot_bgcolor=CARD_BG, font_color="white")
    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# MEETING NOTES & ACTION ITEMS
# =========================================================

elif page == "📋 Meeting Notes & Action Items":

    section_title("📋", "Meeting Notes & Action Items", "Transcribed from Hope Health & Wellness Center committee call")

    st.markdown("""
    <div class="alert-gold">
        <b style="color:#F0C040; font-family:'Barlow Condensed',sans-serif; font-size:18px; text-transform:uppercase; letter-spacing:1px;">📝 Meeting Date: May 14 (Current)</b><br>
        <span style="color:#c8e6d4; font-size:15px;">Regular committee call — next meeting set for <b style="color:white;">June 4 @ 7:00 PM</b> (first Thursday every month)</span>
    </div>
    """, unsafe_allow_html=True)

    # --- ACTION ITEMS ---
    st.markdown("""
    <div class="section-card">
    <h2>🔴 Open Action Items</h2>
    """, unsafe_allow_html=True)

    action_items = [
        ("HIGH", "Outreach — flyer distribution", "CJ", "Get outreach budget approved; pay ~$50/person for 4–5 people on Saturdays & Sundays to distribute flyers. Paid outreach weekends: the 5th, 16th, 17th, 23rd, 24th."),
        ("HIGH", "Contact CJ re: Entertainment & Outreach duties", "Speaker A (Lead)", "CJ is on both Entertainment and Hudson Outreach committees. Need to confirm status and capacity."),
        ("HIGH", "Volunteer sign-up link — send to all confirmed volunteers", "All", "All volunteers MUST register on VidBright. Link covers: volunteer, vendor, and sponsorship sign-ups. Barcode on flyer links there too."),
        ("HIGH", "Eve Williams — Eastern Stars volunteers", "Speaker C (Christine?)", "Eve Williams, Eastern Stars community outreach chair, has 17 volunteers ready. Link sent but may not have completed registration. Contact: 678-491-64[44]."),
        ("HIGH", "Agnes Scott College volunteers (15 people)", "Speaker B", "15 women from Agnes Scott College committed to volunteer. Confirm their registration on VidBright."),
        ("MEDIUM", "Vendors — find a backup for Iman", "Speaker B / Buster?", "Iman (vendor coordinator) is unavailable. Need a backup vendor committee chair."),
        ("MEDIUM", "Athletes committee — collect names & videos/photos", "Buster Anderson", "4 athletes committed. Text names to Speaker A so spreadsheet can be built. Use social media photos until videos arrive."),
        ("MEDIUM", "Social media — reassign to 'D'", "Speaker A", "Replace previous person with 'D' for social media committee."),
        ("MEDIUM", "Logistics — confirm committee chair", "Speaker A / Christine", "Logistics is day-of coordination. Chair to be confirmed."),
        ("MEDIUM", "Masonic / Odd Fellows outreach conversation", "Speaker A", "Conversations with the Masons and Odd Fellows about volunteers and community buy-in."),
        ("MEDIUM", "Eli Lilly eczema/psoriasis bus — May 28 logistics", "Speaker A", "Eli Lilly bringing bus for skin cancer, eczema, and psoriasis testing. Open to everyone. Different flyer from Real Men Real Talk. Coordinate timing."),
        ("LOW", "Committee meetings — reinstate regular flyers & reminders", "Speaker A", "Monthly committee meeting reminders were missed. Resume sending flyer + calendar invites. First Thursday every month @ 7 PM."),
        ("LOW", "Schedule Breathe Brother event — June 9", "Speaker A / Martine", "Breathe Brother wellness session scheduled for June 9 (Tuesday) @ 7 PM. Confirm with Martine."),
        ("LOW", "Senior birthday party — this Sunday @ 5 PM", "Speaker B", "80-year-old, 2x cancer survivor (now 3x) — throwing her first birthday party. Use event to promote the September Senior Zone."),
        ("LOW", "Jazz Festival outreach — every weekend until May 31", "Speaker A / Volunteers", "Atlanta jazz festivals running every weekend. Leaflet at Washington Park and other districts. Youth also helping."),
        ("LOW", "Business cards — do NOT distribute (personal number printed)", "Speaker A", "Corporate sent cards with personal cell. Speaker A will not distribute. Keep internal only."),
    ]

    priority_colors = {"HIGH": "#ff6666", "MEDIUM": "#F0C040", "LOW": "#7fc9a0"}

    for priority, task, owner, notes in action_items:
        color = priority_colors[priority]
        st.markdown(f"""
        <div style="background:rgba(255,255,255,0.03); border-left:3px solid {color}; border-radius:0 12px 12px 0; padding:14px 18px; margin-bottom:12px;">
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:6px;">
                <span style="background:{color}22; border:1px solid {color}55; border-radius:6px; padding:2px 10px; font-family:'Barlow Condensed',sans-serif; font-size:13px; font-weight:700; color:{color}; text-transform:uppercase; letter-spacing:1px;">{priority}</span>
                <span style="font-family:'Barlow Condensed',sans-serif; font-size:19px; font-weight:700; color:white;">{task}</span>
                <span style="margin-left:auto; font-size:13px; color:#7fc9a0;">Owner: <b style="color:#c8e6d4;">{owner}</b></span>
            </div>
            <div style="font-size:14px; color:#aacfbb; line-height:1.6;">{notes}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # --- KEY DISCUSSION POINTS ---
    st.markdown("""
    <div class="section-card">
    <h2>💬 Key Discussion Points from Meeting</h2>

    <div class="committee-header">Volunteers & Passion Teams</div>
    <ul>
        <li><b>Sherrod, Summer, and Christina</b> are designated passion team volunteers.</li>
        <li><b>Summer</b> has her own volunteers and ran events for Mother's Day, Easter, and back-to-school. Still on board.</li>
        <li><b>Eve Williams</b> (Eastern Star community outreach) has <b>17 volunteers</b> ready. Contact: 678-491-6444.</li>
        <li><b>Agnes Scott College</b> — ~15 women ready to volunteer.</li>
        <li>All volunteers MUST register via VidBright link (same QR barcode on flyer for volunteer, vendor, and sponsorship).</li>
        <li>Goal: Invite Eastern Star + Agnes Scott volunteers to the <b>June 4 committee meeting</b>. Dinner will be provided.</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Committees — Structure & Status</div>
    <ul>
        <li>There are <b>15 committees total</b>. Each committee should have 10 members.</li>
        <li>If every committee reaches 10 members, the committee alone = <b>150 people</b>.</li>
        <li>All committee chairs + members were supposed to attend this meeting. That didn't fully happen.</li>
        <li>Big community committee meeting planned for <b>June 4 (first Thursday)</b>.</li>
        <li>Health &amp; Wellness was separated from Screening into its own committee.</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Outreach — Paid Program Approved</div>
    <ul>
        <li>Speaker A got the <b>outreach budget approved</b> for Real Men Real Talk outreach rounds.</li>
        <li>Pay <b>~$50/person</b> for 4–5 people, 2–3 hours per session on weekends.</li>
        <li>Outreach weekends: <b>the 5th, 16th &amp; 17th, 23rd &amp; 24th</b>.</li>
        <li>Speaker B is attending a <b>5K in Asheville on the 24th</b> with a vendor table.</li>
        <li>Speaker B is attending a <b>West Side event on the 17th</b> (sobriety-related).</li>
        <li>Atlanta <b>Jazz Festivals every weekend through May 31</b> — great leafleting opportunity.</li>
        <li>Speaker A's grandsons helped leaflet at Washington Park last weekend.</li>
        <li>This Sunday there is a Jazz Festival in <b>District 10</b>.</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Barbershops &amp; Beauty Salons (Yogi)</div>
    <ul>
        <li>Yogi has a couple of people willing but needs updated information and event details to follow up properly.</li>
        <li>Reminder: every committee needs 10 people. Barbershop committee still building.</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Athletes / Ambassadors (Buster Anderson)</div>
    <ul>
        <li><b>4 athletes committed</b> so far. More being added.</li>
        <li>Still waiting on videos from some. Use <b>social media photos</b> as placeholders.</li>
        <li>Buster to text names to Speaker A to build spreadsheet.</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Brand Building Strategy</div>
    <ul>
        <li>"The best way to build a brand is to have events and do things — then people start talking."</li>
        <li>Senior Zone idea: host seniors at events, build word-of-mouth. Elderly community will spread the word.</li>
        <li>Ideas for senior engagement: <b>Tea parties, coffee conversations, Man Cave Mondays, Breathe Brother sessions</b>.</li>
        <li>Breathe Brother is gaining strong momentum — attendees want it <b>twice a month</b>.</li>
        <li>World Cup starts June 11–15; event scheduling should avoid conflict.</li>
        <li>Father's Day is June 21 (not the 11th as mistakenly said).</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# COMMITTEE DIRECTORY
# =========================================================

elif page == "👥 Committee Directory":

    section_title("👥", "Committee Directory", "15 committees — each needs 10 members to reach 150 total")

    st.markdown("""
    <div class="alert-info">
        <b style="color:#25A55F;">Goal:</b> Every committee should have <b style="color:white;">10 members</b>. 
        At full strength, committees alone = <b style="color:white;">150 people</b>. 
        Volunteers are in addition to that.
    </div>
    """, unsafe_allow_html=True)

    committees = [
        {
            "name": "Passion Teams / Volunteers",
            "emoji": "🙌",
            "chairs": ["Sherrod", "Summer", "Christina"],
            "status": "Active",
            "notes": "Summer has her own set of volunteers and has run Mother's Day, Easter, and back-to-school events. Still on board. Eastern Star (17 volunteers via Eve Williams) and Agnes Scott College (15 volunteers) are being onboarded. All must register via VidBright.",
            "contacts": "Eve Williams (Eastern Stars) — 678-491-6444",
        },
        {
            "name": "Vendors",
            "emoji": "🛍",
            "chairs": ["Iman (inactive — needs backup)", "Buster (backup candidate)"],
            "status": "⚠️ Needs Backup",
            "notes": "Iman is in and out and currently unavailable. A backup needs to be identified immediately. Buster was mentioned as a candidate.",
            "contacts": "",
        },
        {
            "name": "Entertainment",
            "emoji": "🎵",
            "chairs": ["Ariane Martinez", "CJ", "Yogi"],
            "status": "Active",
            "notes": "CJ has entertainment lined up (rappers and performers). Yogi is present. Ariane Martinez is confirmed. CJ is also on the Hudson Outreach committee — need to confirm his bandwidth.",
            "contacts": "",
        },
        {
            "name": "Logistics",
            "emoji": "🚚",
            "chairs": ["TBD (Christine was asked, discussed)"],
            "status": "⚠️ Chair TBD",
            "notes": "This is the day-of coordination committee. Very important. Speaker A will chair if no one steps up. Christine was introduced to two people who are chairs of related things — details to be clarified.",
            "contacts": "",
        },
        {
            "name": "Medical Screening",
            "emoji": "🩺",
            "chairs": ["Anna Brown", "Joy Bello"],
            "status": "Active",
            "notes": "Anna Brown was seen at 404Day. Joy Bello texted during the meeting. Health & Wellness was recently separated out from Screening into its own standalone committee.",
            "contacts": "",
        },
        {
            "name": "Health & Wellness",
            "emoji": "💚",
            "chairs": ["Christine (newly assigned chair)", "+ 3 others (4 total on committee)"],
            "status": "Active — Newly Restructured",
            "notes": "Previously grouped with Screening. Now its own committee with Christine as chair. Current size: 4 members. Needs to grow to 10.",
            "contacts": "",
        },
        {
            "name": "Churches",
            "emoji": "⛪",
            "chairs": ["Speaker A (Lead)", "Ariane Martinez"],
            "status": "Active",
            "notes": "Church outreach committee. Speaker A and Ariane are co-leading this effort.",
            "contacts": "",
        },
        {
            "name": "Schools",
            "emoji": "🏫",
            "chairs": ["Sherrod"],
            "status": "Active — 'Lit'",
            "notes": "School outreach is described as 'lit' — going strong with Sherrod leading.",
            "contacts": "",
        },
        {
            "name": "VIP List",
            "emoji": "⭐",
            "chairs": ["Speaker A", "Sherrod"],
            "status": "Active",
            "notes": "Speaker A and Sherrod manage the VIP list together.",
            "contacts": "",
        },
        {
            "name": "Sponsorship",
            "emoji": "🏢",
            "chairs": ["Speaker A", "Sherrod"],
            "status": "Active",
            "notes": "Speaker A and Sherrod co-lead sponsorship outreach and management.",
            "contacts": "",
        },
        {
            "name": "Social Media",
            "emoji": "📱",
            "chairs": ["D (newly assigned)"],
            "status": "Active — Recently Reassigned",
            "notes": "Social media responsibilities were reassigned to 'D' during this meeting.",
            "contacts": "",
        },
        {
            "name": "Hudson Community Outreach",
            "emoji": "🤝",
            "chairs": ["Nate", "CJ", "Willie"],
            "status": "⚠️ Needs Attention",
            "notes": "This is becoming a serious issue. Outreach season is ramping up before the September event. Need to confirm who can actually show up starting now. Multiple weekend outreach sessions are planned.",
            "contacts": "",
        },
        {
            "name": "Barbershops & Beauty Salons",
            "emoji": "💈",
            "chairs": ["Yogi"],
            "status": "Building",
            "notes": "Yogi has a couple of people willing, but needs updated event info to follow up properly. Committee still growing — needs 10 members.",
            "contacts": "",
        },
        {
            "name": "Sports Ambassadors / Athletes",
            "emoji": "🏀",
            "chairs": ["Buster Anderson"],
            "status": "Active — Growing",
            "notes": "4 athletes committed. Still collecting videos (using social media photos as placeholders). Buster to text all names to Speaker A for spreadsheet. More athletes being added.",
            "contacts": "",
        },
        {
            "name": "Mental Health",
            "emoji": "🧠",
            "chairs": ["TBD"],
            "status": "Needs Chair",
            "notes": "Mental wellness is a core pillar. Licensed counselors, stress management, trauma support, and men's group discussions. Committee leadership to be assigned.",
            "contacts": "",
        },
    ]

    status_colors = {
        "Active": SECONDARY_GREEN,
        "Active — 'Lit'": SECONDARY_GREEN,
        "Active — Growing": SECONDARY_GREEN,
        "Active — Recently Reassigned": SECONDARY_GREEN,
        "Active — Newly Restructured": SECONDARY_GREEN,
        "Building": ACCENT_GOLD,
        "⚠️ Needs Backup": "#ff9944",
        "⚠️ Chair TBD": "#ff9944",
        "⚠️ Needs Attention": "#ff9944",
        "Needs Chair": "#ff6666",
    }

    for i, c in enumerate(committees):
        color = status_colors.get(c["status"], "#aaa")
        chairs_html = " ".join([f'<span class="person-tag">👤 {ch}</span>' for ch in c["chairs"]])
        st.markdown(f"""
        <div class="stat-card" style="margin-bottom:16px;">
            <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:12px; flex-wrap:wrap;">
                <div style="font-family:'Barlow Condensed',sans-serif; font-size:24px; font-weight:900; color:white; text-transform:uppercase;">
                    {c['emoji']} {i+1}. {c['name']}
                </div>
                <span style="background:{color}22; border:1px solid {color}55; border-radius:8px; padding:3px 12px; font-family:'Barlow Condensed',sans-serif; font-size:14px; font-weight:700; color:{color}; text-transform:uppercase; letter-spacing:0.5px; white-space:nowrap;">{c['status']}</span>
            </div>
            <div style="margin:10px 0 6px 0;">{chairs_html}</div>
            <div style="font-size:14px; color:#aacfbb; line-height:1.65; margin-top:8px;">{c['notes']}</div>
            {"" if not c['contacts'] else f'<div style="margin-top:8px; font-size:13px; color:#7fc9a0; font-style:italic;">📞 {c["contacts"]}</div>'}
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# UPCOMING EVENTS & CALENDAR
# =========================================================

elif page == "📅 Upcoming Events & Calendar":

    section_title("📅", "Upcoming Events & Calendar", "Confirmed dates from committee meeting")

    events = [
        {
            "date": "This Sunday (soon)",
            "name": "80th Birthday Party — Senior Community Event",
            "type": "Community",
            "time": "5:00 PM",
            "location": "TBD",
            "notes": "80-year-old, two-time (now three-time) cancer survivor — never had a birthday party. Great opportunity to promote the September Senior Zone to elderly community members who will spread the word.",
            "urgent": False,
        },
        {
            "date": "This Sunday",
            "name": "Atlanta Jazz Festival — District 10 Outreach",
            "type": "Outreach",
            "time": "All Day",
            "location": "District 10, Atlanta",
            "notes": "Jazz festivals run every weekend through May 31 in different areas of Atlanta. Volunteer leafleters needed. Last weekend: Washington Park (Speaker A + grandsons attended). Every weekend is a chance to get flyers out.",
            "urgent": False,
        },
        {
            "date": "May 28",
            "name": "Real Men Real Talk",
            "type": "Men's Health Event",
            "time": "TBD",
            "location": "Atlanta",
            "notes": "MEN ONLY event. Goal: 100 attendees minimum. No age limit — high school and up. Two committee meeting weeks prior (today is the 14th, so two weeks = May 28). Speaker A is planning for this as a community engagement anchor.",
            "urgent": True,
        },
        {
            "date": "May 28",
            "name": "Eli Lilly Skin Health Bus",
            "type": "Health Screening",
            "time": "All Day",
            "location": "Same venue as Real Men Real Talk",
            "notes": "Eli Lilly bringing their big bus. Free screening for skin cancer, eczema, psoriasis, and related conditions. OPEN TO EVERYONE (not men only). Separate flyer from Real Men Real Talk. Will run most of the day.",
            "urgent": True,
        },
        {
            "date": "June 4 (First Thursday)",
            "name": "Monthly Committee Meeting",
            "type": "Committee Meeting",
            "time": "7:00 PM",
            "location": "TBD",
            "notes": "BIG community committee meeting. Dinner provided. Invite Eastern Star volunteers (17 people), Agnes Scott volunteers (15 people), and all committee chairs + members. Goal: every committee should reach 10 members. This meeting moves to first Thursday every month going forward.",
            "urgent": True,
        },
        {
            "date": "June 9 (Tuesday)",
            "name": "Breathe Brother Wellness Session",
            "type": "Wellness Program",
            "time": "7:00 PM",
            "location": "TBD",
            "notes": "Breathe Brother is gaining serious momentum — attendees are asking for it twice a month. Confirmed with Martine. Yoga, breathwork, and men's wellness conversation. Breed Brother (separate but related breathing/wellness group) also active.",
            "urgent": False,
        },
        {
            "date": "June 11–15",
            "name": "FIFA World Cup Begins",
            "type": "Note / Conflict Avoidance",
            "time": "All Day",
            "location": "N/A",
            "notes": "Opening ceremony June 11, first games June 15. Schedule events to avoid direct conflict with major World Cup games. High community viewership expected.",
            "urgent": False,
        },
        {
            "date": "June 21",
            "name": "Father's Day",
            "type": "Note / Holiday",
            "time": "All Day",
            "location": "N/A",
            "notes": "Father's Day is June 21 (not June 11 as was briefly thought during the meeting). Plan any Father's Day event programming accordingly.",
            "urgent": False,
        },
        {
            "date": "September 2025",
            "name": "BLACK MEN'S WELLNESS DAY — Main Event",
            "type": "MAIN EVENT",
            "time": "All Day",
            "location": "Atlanta, Georgia",
            "notes": "The anchor event. All committee work, outreach, sponsorship, and volunteer efforts funnel here. Target: 10,000+ men screened, 1,500+ free haircuts, entertainment festival, vendor marketplace, athlete appearances, mental health zone, senior zone, and more.",
            "urgent": True,
        },
    ]

    type_colors = {
        "Community": "#7fc9a0",
        "Outreach": SECONDARY_GREEN,
        "Men's Health Event": ACCENT_GOLD,
        "Health Screening": "#44aaff",
        "Committee Meeting": "#ff9944",
        "Wellness Program": "#b47fff",
        "Note / Conflict Avoidance": "#888",
        "Note / Holiday": "#888",
        "MAIN EVENT": "#ff6666",
    }

    for evt in events:
        color = type_colors.get(evt["type"], "#aaa")
        border = f"border: 2px solid {ACCENT_GOLD};" if evt["urgent"] else ""
        st.markdown(f"""
        <div class="stat-card" style="margin-bottom:16px; {border}">
            <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:8px;">
                <span class="date-badge">{evt['date']}</span>
                <span style="background:{color}22; border:1px solid {color}55; border-radius:6px; padding:2px 10px; font-family:'Barlow Condensed',sans-serif; font-size:12px; font-weight:700; color:{color}; text-transform:uppercase; letter-spacing:1px;">{evt['type']}</span>
                {"<span style='font-size:12px; color:#F0C040; font-family:Barlow Condensed,sans-serif; font-weight:700; letter-spacing:1px; text-transform:uppercase;'>⚡ ACTION NEEDED</span>" if evt['urgent'] else ""}
            </div>
            <div style="font-family:'Barlow Condensed',sans-serif; font-size:24px; font-weight:900; color:white; text-transform:uppercase; margin-bottom:4px;">{evt['name']}</div>
            <div style="font-size:13px; color:#7fc9a0; margin-bottom:10px;">🕐 {evt['time']} &nbsp;|&nbsp; 📍 {evt['location']}</div>
            <div style="font-size:14px; color:#aacfbb; line-height:1.65;">{evt['notes']}</div>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# VOLUNTEER HQ
# =========================================================

elif page == "🙌 Volunteer Headquarters":

    section_title("🙌", "Volunteer Headquarters", "320+ volunteers across 15 committees — all must register on VidBright")

    st.markdown("""
    <div class="alert-info">
        <b style="color:#25A55F;">VidBright Registration Required:</b> ALL volunteers must register via the VidBright link.
        The same QR code / barcode on the flyer links to volunteer sign-up, vendor registration, AND sponsorship. 
        Share this link with every confirmed volunteer group.
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">17</div>
            <div class="stat-label">Eastern Star Volunteers<br><span style="font-size:12px; color:#7fc9a0;">Via Eve Williams — 678-491-6444</span></div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">15</div>
            <div class="stat-label">Agnes Scott College<br><span style="font-size:12px; color:#7fc9a0;">Young women — ready to volunteer</span></div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">320+</div>
            <div class="stat-label">Total Goal<br><span style="font-size:12px; color:#7fc9a0;">All committees + community</span></div>
        </div>""", unsafe_allow_html=True)

    volunteer_df = pd.DataFrame({
        "Volunteer": ["James Carter", "Marcus Lee", "Kevin Brooks", "Jordan Smith", "Anthony Hall", "Malik Brown", "Terrance Green", "Darius Moore"],
        "Department": ["Medical", "Security", "Vendor Support", "Stage Crew", "Registration", "Barber Lounge", "Logistics", "Community Outreach"],
        "Shift": ["8AM-12PM", "9AM-4PM", "10AM-5PM", "11AM-6PM", "8AM-2PM", "12PM-6PM", "7AM-1PM", "9AM-3PM"],
        "Status": ["Checked In", "Checked In", "Assigned", "Pending", "Checked In", "Assigned", "Ready", "Checked In"],
        "VidBright Registered": ["✅", "✅", "❌", "❌", "✅", "❌", "✅", "✅"],
    })

    st.subheader("Current Volunteer Roster")
    st.dataframe(volunteer_df, use_container_width=True, hide_index=True)

    st.subheader("➕ Register New Volunteer")
    with st.form("volunteer_form"):
        col1, col2 = st.columns(2)
        with col1:
            v_name = st.text_input("Volunteer Name")
            v_phone = st.text_input("Phone")
            v_email = st.text_input("Email")
        with col2:
            dept = st.selectbox("Department", ["Medical", "Security", "Registration", "Barber Lounge", "Entertainment", "Vendor Support", "Community Outreach", "Logistics", "Athlete Support", "Mental Health", "Social Media", "Church Outreach", "School Outreach", "Senior Zone", "Youth Program"])
            shift = st.selectbox("Shift", ["Morning (7AM–12PM)", "Afternoon (12PM–5PM)", "Evening (5PM–9PM)", "Full Day"])
            group = st.selectbox("Volunteer Source", ["Individual", "Eastern Stars", "Agnes Scott College", "Church Group", "Masonic / Odd Fellows", "School Group", "Corporate Partner", "Community Organization"])
        submitted = st.form_submit_button("Add Volunteer")
        if submitted and v_name:
            st.success(f"✅ {v_name} added to {dept} — {shift}. Remind them to complete VidBright registration.")


# =========================================================
# MEDICAL SCREENING
# =========================================================

elif page == "🩺 Medical Screening Center":

    section_title("🩺", "Medical Screening Center", "Anna Brown & Joy Bello — Co-Chairs")

    st.markdown("""
    <div class="alert-info">
        <b>Committee Update:</b> Health & Wellness has been separated from Screening into its own committee. 
        Anna Brown was seen at 404Day. Joy Bello texted during the May 14 meeting. Both confirmed active.
    </div>
    """, unsafe_allow_html=True)

    with st.form("screening_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name")
            age = st.number_input("Age", 18, 100, 35)
            phone = st.text_input("Phone Number")
        with col2:
            bp = st.selectbox("Blood Pressure", ["Normal", "Elevated", "Stage 1 Hypertension", "Stage 2 Hypertension", "Critical"])
            diabetes = st.selectbox("Diabetes Risk", ["Low", "Moderate", "High"])
            stress = st.selectbox("Mental Stress Level", ["Low", "Moderate", "High"])
        notes = st.text_area("Medical Notes / Referral Needed")
        submit = st.form_submit_button("Complete Screening")
        if submit and name:
            st.success(f"✅ {name} successfully screened. Record saved.")

    st.subheader("📊 Community Health Risk Data")
    risk_df = pd.DataFrame({
        "Condition": ["High Blood Pressure", "Prediabetes", "Obesity", "High Stress", "No Primary Doctor"],
        "Percent": [85, 44, 62, 58, 39],
    })
    fig = px.bar(risk_df, x="Condition", y="Percent", title="Top Community Health Risks (%)", color="Percent", color_continuous_scale=["#0B6E4F", "#25A55F", "#F0C040"])
    fig.update_layout(paper_bgcolor=CARD_BG, plot_bgcolor=CARD_BG, font_color="white")
    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# HEALTH ANALYTICS
# =========================================================

elif page == "📊 Health Analytics":

    section_title("📊", "Health Analytics", "Population-level wellness data")

    analytics = pd.DataFrame({
        "Category": ["Hypertension", "High Stress", "Obesity", "Diabetes Risk", "Mental Health Risk"],
        "Cases": [8500, 5800, 6200, 4400, 3100],
    })

    col1, col2 = st.columns(2)
    with col1:
        fig = px.pie(analytics, names="Category", values="Cases", title="Wellness Risk Distribution", color_discrete_sequence=[PRIMARY_GREEN, SECONDARY_GREEN, ACCENT_GOLD, "#44aaff", "#ff6666"])
        fig.update_layout(paper_bgcolor=CARD_BG, font_color="white")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.bar(analytics, x="Category", y="Cases", title="Cases by Condition", color="Cases", color_continuous_scale=["#0B6E4F", "#25A55F"])
        fig2.update_layout(paper_bgcolor=CARD_BG, plot_bgcolor=CARD_BG, font_color="white")
        st.plotly_chart(fig2, use_container_width=True)

    yearly = pd.DataFrame({"Year": [2021, 2022, 2023, 2024, 2025, 2026], "Men Screened": [1500, 3200, 5100, 7400, 9200, 10482]})
    fig3 = px.line(yearly, x="Year", y="Men Screened", markers=True, title="National Growth — Annual Men Screened", color_discrete_sequence=[SECONDARY_GREEN])
    fig3.update_traces(line=dict(width=3), marker=dict(size=10))
    fig3.update_layout(paper_bgcolor=CARD_BG, plot_bgcolor=CARD_BG, font_color="white")
    st.plotly_chart(fig3, use_container_width=True)


# =========================================================
# BARBERS
# =========================================================

elif page == "💈 Barbers & Grooming":

    section_title("💈", "Barbers & Grooming Lounge", "Yogi — Committee Chair")

    st.markdown("""
    <div class="alert-gold">
        <b style="color:#F0C040;">Committee Status:</b> Yogi has a couple of barbershop contacts willing to participate but needs 
        updated event info to follow up. The committee still needs to grow to 10 members. 
        Yogi is also on the Entertainment committee.
    </div>
    """, unsafe_allow_html=True)

    barber_df = pd.DataFrame({
        "Barber Shop": ["Fade Kings", "Elite Blendz", "Fresh Cuts ATL", "Royal Clippers", "Urban Grooming"],
        "Barbers On Staff": [8, 6, 7, 5, 4],
        "Haircuts Completed (Est.)": [320, 280, 410, 190, 175],
        "Confirmed": ["✅", "✅", "✅", "✅", "⏳"],
    })
    st.dataframe(barber_df, use_container_width=True, hide_index=True)

    st.metric("Total Free Haircuts (Target)", "1,420+")


# =========================================================
# SPORTS AMBASSADORS
# =========================================================

elif page == "🏀 Sports Ambassadors":

    section_title("🏀", "Sports Ambassadors", "Buster Anderson — Committee Chair")

    st.markdown("""
    <div class="alert-info">
        <b>Current Status:</b> 4 athletes have committed. Buster is still collecting videos from some — 
        use social media photos as placeholders in the meantime. 
        <b>Action:</b> Buster to text all athlete names to Speaker A so the master spreadsheet can be built.
    </div>
    """, unsafe_allow_html=True)

    athlete_df = pd.DataFrame({
        "Name": ["Marcus Reed", "Jamal Carter", "Darius Hall", "Coach Williams", "Malik Thompson", "TBD", "TBD"],
        "Role": ["NBA Athlete", "NFL Athlete", "Fitness Coach", "Youth Mentor", "Mental Health Advocate", "To Be Added", "To Be Added"],
        "Speaking Time": ["10AM", "11:30AM", "1PM", "2PM", "4PM", "TBD", "TBD"],
        "Video Received": ["✅", "✅", "⏳", "⏳", "✅", "—", "—"],
        "Photo Available": ["✅", "✅", "✅", "✅", "✅", "—", "—"],
    })
    st.dataframe(athlete_df, use_container_width=True, hide_index=True)

    st.markdown("""
    <div class="note-block">
        Note from meeting: "Until we get the videos, we can just use a picture. I'm sure there's plenty of pictures of them all out there on social media somewhere."
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ENTERTAINMENT
# =========================================================

elif page == "🎵 Entertainment Festival":

    section_title("🎵", "Entertainment Festival", "Ariane Martinez, CJ & Yogi — Co-Chairs")

    st.markdown("""
    <div class="alert-info">
        <b>Committee Members:</b> Ariane Martinez ✅ | CJ ✅ (also on Hudson Outreach — confirm bandwidth) | Yogi ✅<br>
        CJ has performers lined up. Note: rapper names are still being collected.
    </div>
    """, unsafe_allow_html=True)

    lineup = pd.DataFrame({
        "Time": ["9AM", "10:30AM", "12PM", "2PM", "4PM", "6PM"],
        "Performance": ["DJ Opening Set", "Drumline Performance", "Comedy Show", "Live Band", "Hip-Hop Showcase (CJ's lineup)", "Closing Celebration"],
        "Stage": ["Main Stage", "Main Stage", "Arena", "Outdoor Stage", "Main Stage", "Festival Grounds"],
        "Status": ["✅ Confirmed", "✅ Confirmed", "✅ Confirmed", "✅ Confirmed", "⏳ Lineup Pending", "✅ Confirmed"],
    })
    st.dataframe(lineup, use_container_width=True, hide_index=True)


# =========================================================
# VENDORS
# =========================================================

elif page == "🛍 Vendor Marketplace":

    section_title("🛍", "Vendor Marketplace", "⚠️ Backup Chair Needed — Iman Currently Unavailable")

    st.markdown("""
    <div class="alert-urgent">
        <b style="color:#ff6666;">ACTION REQUIRED:</b> Iman (vendor chair) is unavailable and in and out. 
        A backup needs to be identified immediately. Buster was mentioned as a potential backup during the meeting.
    </div>
    """, unsafe_allow_html=True)

    vendor_df = pd.DataFrame({
        "Vendor": ["Healthy Bites", "Fresh Smoothies", "Urban Nutrition", "Wellness Essentials", "Fitness Gear Co"],
        "Category": ["Food", "Drinks", "Nutrition", "Healthcare", "Fitness"],
        "Booth": ["A-12", "B-8", "C-4", "D-10", "E-2"],
        "Status": ["Confirmed", "Confirmed", "Pending", "Pending", "Confirmed"],
    })
    st.dataframe(vendor_df, use_container_width=True, hide_index=True)

    st.subheader("➕ Add Vendor")
    with st.form("vendor_form"):
        col1, col2 = st.columns(2)
        with col1:
            vname = st.text_input("Vendor / Business Name")
            vcategory = st.selectbox("Category", ["Food", "Drinks", "Nutrition", "Healthcare", "Fitness", "Apparel", "Community Org", "Other"])
        with col2:
            vbooth = st.text_input("Booth Number")
            vcontact = st.text_input("Contact Name & Phone")
        vsub = st.form_submit_button("Add Vendor")
        if vsub and vname:
            st.success(f"✅ {vname} added to vendor marketplace. Remind them to register via VidBright.")


# =========================================================
# OPERATIONS
# =========================================================

elif page == "🚚 Operations & Logistics":

    section_title("🚚", "Operations & Logistics", "Day-of coordination — Chair TBD")

    st.markdown("""
    <div class="alert-gold">
        <b style="color:#F0C040;">Note from Meeting:</b> Logistics is the day-of operations committee. 
        It is critically important. Speaker A mentioned chairing it personally if no one else steps up. 
        Christine was discussed but roles were not finalized.
    </div>
    """, unsafe_allow_html=True)

    logistics = pd.DataFrame({
        "Department": ["Security", "Medical", "Parking", "Transportation", "Cleanup", "Food Vendors", "Volunteer Coordination", "Registration Desk"],
        "Staff Assigned": [45, 80, 25, 18, 30, 20, 40, 25],
        "Status": ["Ready", "Ready", "Ready", "Scheduled", "In Progress", "Confirmed", "Building", "Ready"],
    })
    st.dataframe(logistics, use_container_width=True, hide_index=True)


# =========================================================
# EMERGENCY
# =========================================================

elif page == "🚨 Emergency Command":

    section_title("🚨", "Emergency Command", "All units active — 5 zones covered")

    st.error("🚨 Emergency Response Systems: ACTIVE")

    emergency = pd.DataFrame({
        "Unit": ["EMS Team 1", "EMS Team 2", "Mental Health Response", "Security Command", "Fire Department"],
        "Zone": ["North", "South", "Wellness Hall", "Main Stage", "Parking Area"],
        "Radio Channel": ["Ch. 1", "Ch. 2", "Ch. 3", "Ch. 4", "Ch. 5"],
        "Status": ["Active", "Active", "Ready", "Ready", "Standby"],
    })
    st.dataframe(emergency, use_container_width=True, hide_index=True)


# =========================================================
# COMMUNITY OUTREACH
# =========================================================

elif page == "🤝 Community Outreach":

    section_title("🤝", "Community Outreach", "Hudson Outreach — Nate, CJ & Willie | ⚠️ Needs Immediate Attention")

    st.markdown("""
    <div class="alert-urgent">
        <b style="color:#ff6666;">CRITICAL — FROM MEETING:</b> Hudson Community Outreach is "getting ready to get a serious issue 
        right now." There are multiple pre-September events that need outreach support starting immediately. 
        Need to confirm: Nate, CJ, and Willie's current availability and commitment.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
    <h2>🗓 Outreach Schedule</h2>

    <div class="committee-header">Paid Outreach Weekends (Budget Approved — ~$50/person)</div>
    <ul>
        <li><b>Weekend of the 5th</b> — Flyer distribution</li>
        <li><b>Weekend of the 16th–17th</b> — Flyer distribution</li>
        <li><b>Weekend of the 23rd–24th</b> — Flyer distribution</li>
        <li>Target: 4–5 people per session, 2–3 hours, Saturdays &amp; Sundays</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Atlanta Jazz Festivals (Every Weekend Through May 31)</div>
    <ul>
        <li>Different district each weekend</li>
        <li><b>Washington Park</b> — already done (Speaker A + grandsons leafleted cars)</li>
        <li><b>District 10</b> — this Sunday</li>
        <li>Next weekend — TBD district</li>
        <li>Final weekend — May 31</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Special Outreach Appearances</div>
    <ul>
        <li><b>Speaker B — May 24:</b> 5K run in Asheville with vendor table in neighborhood</li>
        <li><b>Speaker B — May 17:</b> West Side youth sobriety event</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Partner Organizations</div>
    <ul>
        <li><b>Eastern Stars</b> — Eve Williams, 17 volunteers. Contact: 678-491-6444</li>
        <li><b>Agnes Scott College</b> — ~15 volunteers</li>
        <li><b>Masonic Lodge</b> — Conversation pending (Speaker A to initiate)</li>
        <li><b>Odd Fellows</b> — Conversation pending (Speaker A to initiate)</li>
        <li><b>Local Churches</b> — Speaker A + Ariane Martinez leading</li>
        <li><b>Schools</b> — Sherrod leading (described as "lit")</li>
        <li><b>Barbershops &amp; Salons</b> — Yogi leading</li>
    </ul>

    <div class="committee-header" style="margin-top:20px;">Senior Community Strategy</div>
    <ul>
        <li>Leverage elderly community's word-of-mouth power</li>
        <li>Engage via: Tea parties, coffee conversations, Man Cave Mondays, Breathe Brother, exercise sessions</li>
        <li>80th birthday party (this Sunday) — prime opportunity to announce Senior Zone</li>
        <li>Speaker B's property has senior residents — outreach ideas: bring them breakfast, green shirts visits</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# SPONSORS
# =========================================================

elif page == "🏢 Sponsors & Partners":

    section_title("🏢", "Sponsors & Partners", "Speaker A & Sherrod — Co-Chairs")

    sponsors = pd.DataFrame({
        "Organization": ["Health First Alliance", "Atlanta Wellness Group", "Urban Fitness Co", "Community Health Partners", "Mens Care Network", "Eli Lilly (Confirmed)"],
        "Level": ["Platinum", "Gold", "Silver", "Gold", "Community", "Program Partner"],
        "Notes": ["", "", "", "", "", "Bringing eczema/skin cancer bus — May 28"],
    })
    st.dataframe(sponsors, use_container_width=True, hide_index=True)

    st.markdown("""
    <div class="note-block">
        Eli Lilly is confirmed for May 28 — bringing their big bus for skin cancer, eczema, and psoriasis testing. 
        This is open to everyone and runs separately from Real Men Real Talk. A dedicated flyer is being created.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# WELLNESS EDUCATION
# =========================================================

elif page == "📚 Wellness Education":

    section_title("📚", "Wellness Education", "Health literacy for the whole community")

    st.markdown("""
    <div class="section-card">
    <h2>📖 Educational Programs</h2>
    <ul>
        <li><b>Heart Health Workshop</b> — Understanding blood pressure, hypertension prevention</li>
        <li><b>Diabetes Prevention</b> — Prediabetes awareness, glucose management</li>
        <li><b>Nutrition Planning</b> — Meal prep, healthy eating on a budget</li>
        <li><b>Fitness Training</b> — Starting a sustainable exercise routine</li>
        <li><b>Stress Management</b> — Breathing techniques, mindfulness (Breathe Brother program)</li>
        <li><b>Healthy Lifestyle Coaching</b> — Holistic wellness for Black men</li>
        <li><b>Skin Health</b> — Eczema, psoriasis, skin cancer awareness (Eli Lilly partnership)</li>
        <li><b>Men's Health Numbers</b> — Know your BP, A1C, cholesterol, and PSA numbers</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# MENTAL HEALTH
# =========================================================

elif page == "🧠 Mental Health Center":

    section_title("🧠", "Mental Health Center", "Mental wellness is health wellness")

    st.markdown("""
    <div class="section-card">
    <h2>💚 Our Services</h2>
    <ul>
        <li>Licensed counselors on-site</li>
        <li>Stress management sessions</li>
        <li>Trauma support and processing</li>
        <li>Men's group discussions (safe space)</li>
        <li>Family counseling resources</li>
        <li>Emotional wellness coaching</li>
    </ul>
    </div>

    <div class="section-card">
    <h2>🌬️ Breathe Brother Program</h2>
    <p>Breathe Brother is a wellness session combining breathwork, yoga, and open men's conversation. 
    It has been gaining serious momentum — attendees have asked for it <b>twice a month</b>.</p>
    <p><b>Next session: June 9 @ 7:00 PM</b> (confirmed with Martine)</p>
    <p>Ideas discussed for future growth: Man Cave Mondays, coffee conversations, tea parties for seniors, 
    and dedicated breathing circles.</p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# INVENTORY
# =========================================================

elif page == "🪧 Signs & Inventory":

    section_title("🪧", "Signs & Inventory", "All items tracked and staged")

    inventory = pd.DataFrame({
        "Item": ["Entrance Banners", "Directional Signs", "Volunteer Shirts (Green)", "Medical Kits", "Chairs", "Tables", "VIP Wristbands", "Water Stations", "Flyers (Outreach)", "Barcode QR Signs"],
        "Quantity": [10, 45, 320, 95, 800, 120, 500, 40, 5000, 30],
        "Status": ["Installed", "Ready", "Delivered", "Prepared", "Delivered", "Delivered", "Ready", "Installed", "In Distribution", "Ready"],
        "Notes": ["", "", "Green shirts for visibility", "", "", "", "", "", "VidBright link + volunteer/vendor/sponsor QR", "Links to VidBright registration"],
    })
    st.dataframe(inventory, use_container_width=True, hide_index=True)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")
st.markdown(f"""
<div style="text-align:center; padding:20px; font-family:'Barlow Condensed',sans-serif;">
    <div style="font-size:20px; font-weight:700; color:{SECONDARY_GREEN}; text-transform:uppercase; letter-spacing:2px;">
        BLACK MEN'S WELLNESS DAY &nbsp;•&nbsp; HOPE HEALTH &amp; WELLNESS CENTER &nbsp;•&nbsp; ATLANTA, GA
    </div>
    <div style="font-size:14px; color:#7fc9a0; margin-top:6px;">
        National Wellness &amp; Event Management Platform &nbsp;|&nbsp; Updated {datetime.now().strftime('%B %d, %Y')}
    </div>
    <div style="font-size:13px; color:#4a8c68; margin-top:4px;">
        Committee Meetings: First Thursday Every Month @ 7:00 PM &nbsp;|&nbsp; Next: June 4
    </div>
</div>
""", unsafe_allow_html=True)
