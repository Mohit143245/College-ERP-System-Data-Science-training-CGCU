import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="College ERP Dashboard",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef4ff 0%, #f8fbff 100%);
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #102a43;
    text-align: center;
    margin-bottom: 5px;
}

.sub-title {
    font-size: 18px;
    color: #52616b;
    text-align: center;
    margin-bottom: 30px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
    text-align: center;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: #0f4c81;
}

.metric-label {
    font-size: 14px;
    color: #52616b;
}

.section-title {
    font-size: 25px;
    font-weight: 700;
    color: #102a43;
    margin-top: 30px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_excel(
        "data/college_erp_clean_4000_rows.xlsx",
        sheet_name="College_ERP_Data"
    )
    return df

df = load_data()

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🎓 College ERP Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Academic, Fees, Attendance, Library, Hostel and Placement Insights</div>',
    unsafe_allow_html=True
)

st.info(
    "This College ERP Dashboard analyzes student records, academic performance, attendance, "
    "fee payments, internships, placements, library usage, hostel status and transport details. "
    "It helps college management quickly understand student performance and operational trends."
)

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.title("🔎 Dashboard Filters")

all_departments = sorted(df["Department"].dropna().unique())
department = st.sidebar.multiselect(
    "Select Department",
    options=["All Departments"] + all_departments,
    default=["All Departments"]
)
if "All Departments" in department:
    department = all_departments

all_programs = sorted(df["Program"].dropna().unique())
program = st.sidebar.multiselect(
    "Select Program",
    options=["All Programs"] + all_programs,
    default=["All Programs"]
)
if "All Programs" in program:
    program = all_programs

all_semesters = sorted(df["Semester"].dropna().unique())
semester = st.sidebar.multiselect(
    "Select Semester",
    options=["All Semesters"] + all_semesters,
    default=["All Semesters"]
)
if "All Semesters" in semester:
    semester = all_semesters

all_gender = sorted(df["Gender"].dropna().unique())
gender = st.sidebar.multiselect(
    "Select Gender",
    options=["All Gender"] + all_gender,
    default=["All Gender"]
)
if "All Gender" in gender:
    gender = all_gender

# ---------------- FILTER DATA ----------------
filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Program"].isin(program)) &
    (df["Semester"].isin(semester)) &
    (df["Gender"].isin(gender))
]

st.sidebar.markdown("---")
st.sidebar.write("Filtered Records:", len(filtered_df))

if filtered_df.empty:
    st.warning("No data found for selected filters. Please change filter options.")
    st.stop()

# ---------------- KPI CARDS ----------------
total_students = len(filtered_df)
avg_attendance = round(filtered_df["Attendance_Percent"].mean(), 2)
avg_cgpa = round(filtered_df["CGPA"].mean(), 2)
placed_students = filtered_df[filtered_df["Placement_Status"] == "Placed"].shape[0]
internships_completed = filtered_df[
    filtered_df["Internship_Status"] == "Completed"
].shape[0]

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{total_students}</div>
        <div class="metric-label">Total Students</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_attendance}%</div>
        <div class="metric-label">Avg Attendance</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_cgpa}</div>
        <div class="metric-label">Avg CGPA</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{placed_students}</div>
        <div class="metric-label">Placed Students</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{internships_completed}</div>
        <div class="metric-label">Internships Completed</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- ACADEMIC OVERVIEW ----------------
st.markdown('<div class="section-title">📊 Academic Overview</div>', unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    dept_count = filtered_df["Department"].value_counts().reset_index()
    dept_count.columns = ["Department", "Students"]

    fig = px.bar(
        dept_count,
        x="Department",
        y="Students",
        title="Students by Department",
        text="Students",
        template="plotly_white"
    )
    fig.update_traces(textposition="outside")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.pie(
        filtered_df,
        names="Gender",
        title="Gender Distribution",
        hole=0.45,
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    fig = px.histogram(
        filtered_df,
        x="Attendance_Percent",
        nbins=25,
        title="Attendance Distribution",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c4:
    fig = px.box(
        filtered_df,
        x="Department",
        y="CGPA",
        title="CGPA Distribution by Department",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------- FEES SECTION ----------------
st.markdown('<div class="section-title">💰 Fees & Payment Insights</div>', unsafe_allow_html=True)

c5, c6 = st.columns(2)

with c5:
    payment_count = filtered_df["Payment_Status"].value_counts().reset_index()
    payment_count.columns = ["Payment Status", "Students"]

    fig = px.bar(
        payment_count,
        x="Payment Status",
        y="Students",
        color="Payment Status",
        title="Payment Status Overview",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c6:
    fee_by_dept = filtered_df.groupby("Department")["Fee_Paid"].sum().reset_index()

    fig = px.bar(
        fee_by_dept,
        x="Department",
        y="Fee_Paid",
        title="Fee Collection by Department",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------- PLACEMENT SECTION ----------------
st.markdown('<div class="section-title">💼 Placement & Internship Insights</div>', unsafe_allow_html=True)

c7, c8 = st.columns(2)

with c7:
    fig = px.pie(
        filtered_df,
        names="Placement_Status",
        title="Placement Status",
        hole=0.45,
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c8:
    placed_df = filtered_df[filtered_df["Placement_Status"] == "Placed"]
    placement_dept = placed_df["Department"].value_counts().reset_index()
    placement_dept.columns = ["Department", "Placed Students"]

    fig = px.bar(
        placement_dept,
        x="Department",
        y="Placed Students",
        title="Placed Students by Department",
        text="Placed Students",
        template="plotly_white"
    )
    fig.update_traces(textposition="outside")
    st.plotly_chart(fig, use_container_width=True)

c9, c10 = st.columns(2)

with c9:
    internship_count = filtered_df["Internship_Status"].value_counts().reset_index()
    internship_count.columns = ["Internship Status", "Students"]

    fig = px.bar(
        internship_count,
        x="Internship Status",
        y="Students",
        color="Internship Status",
        title="Internship Status",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c10:
    package_df = filtered_df[filtered_df["Package_LPA"] > 0]

    fig = px.histogram(
        package_df,
        x="Package_LPA",
        nbins=20,
        title="Package Distribution in LPA",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------- LIBRARY & LMS SECTION ----------------
st.markdown('<div class="section-title">📚 Library & LMS Activity</div>', unsafe_allow_html=True)

c11, c12 = st.columns(2)

with c11:
    library_dept = filtered_df.groupby("Department")["Library_Books_Issued"].sum().reset_index()

    fig = px.bar(
        library_dept,
        x="Department",
        y="Library_Books_Issued",
        title="Library Books Issued by Department",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c12:
    lms_dept = filtered_df.groupby("Department")["LMS_Login_Count"].mean().reset_index()

    fig = px.line(
        lms_dept,
        x="Department",
        y="LMS_Login_Count",
        markers=True,
        title="Average LMS Login Count by Department",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------- HOSTEL & TRANSPORT ----------------
st.markdown('<div class="section-title">🏫 Hostel & Transport Insights</div>', unsafe_allow_html=True)

c13, c14 = st.columns(2)

with c13:
    fig = px.pie(
        filtered_df,
        names="Hostel_Status",
        title="Hostel Status",
        hole=0.45,
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

with c14:
    transport_count = filtered_df["Transport_Mode"].value_counts().reset_index()
    transport_count.columns = ["Transport Mode", "Students"]

    fig = px.bar(
        transport_count,
        x="Transport Mode",
        y="Students",
        color="Transport Mode",
        title="Transport Mode Distribution",
        template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------- SEABORN HEATMAP ----------------
st.markdown('<div class="section-title">🔥 Correlation Heatmap using Seaborn</div>', unsafe_allow_html=True)

numeric_cols = [
    "Attendance_Percent",
    "Internal_Marks",
    "External_Marks",
    "Total_Marks",
    "CGPA",
    "Fee_Total",
    "Fee_Paid",
    "Fee_Due",
    "Library_Books_Issued",
    "LMS_Login_Count",
    "Assignments_Submitted",
    "Package_LPA"
]

corr = filtered_df[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(12, 6))
sns.heatmap(
    corr,
    annot=True,
    cmap="Blues",
    linewidths=0.5,
    ax=ax
)
plt.title("Correlation Between Academic, Fees and Activity Metrics")
st.pyplot(fig)

# ---------------- DATA PREVIEW ----------------
st.markdown('<div class="section-title">📄 Student ERP Data Preview</div>', unsafe_allow_html=True)

with st.expander("View Filtered Data"):
    st.dataframe(filtered_df, use_container_width=True)

# ---------------- DOWNLOAD DATA ----------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_college_erp_data.csv",
    mime="text/csv"
)

# ---------------- STUDENT RISK ANALYSIS ----------------
st.markdown('<div class="section-title">⚠️ Student Risk Analysis</div>', unsafe_allow_html=True)

risk_df = filtered_df[
    (filtered_df["Attendance_Percent"] < 60) |
    (filtered_df["CGPA"] < 5.5) |
    (filtered_df["Fee_Due"] > 0)
]

st.write("Students who may need academic or administrative attention:")

st.dataframe(
    risk_df[[
        "Student_ID",
        "Student_Name",
        "Department",
        "Semester",
        "Attendance_Percent",
        "CGPA",
        "Fee_Due"
    ]],
    use_container_width=True
)

# ---------------- TOP 10 STUDENTS ----------------
st.markdown('<div class="section-title">🏆 Top 10 Student Performers</div>', unsafe_allow_html=True)

top_students = filtered_df.sort_values(
    by=["CGPA", "Attendance_Percent"],
    ascending=False
).head(10)

st.dataframe(
    top_students[[
        "Student_ID",
        "Student_Name",
        "Department",
        "Program",
        "Semester",
        "CGPA",
        "Attendance_Percent",
        "Placement_Status"
    ]],
    use_container_width=True
)

# ---------------- BEST ATTENDANCE STUDENTS ----------------
st.markdown('<div class="section-title">📈 Top 10 Students by Attendance</div>', unsafe_allow_html=True)

best_attendance = filtered_df.sort_values(
    by="Attendance_Percent",
    ascending=False
).head(10)

st.dataframe(
    best_attendance[[
        "Student_ID",
        "Student_Name",
        "Department",
        "Program",
        "Semester",
        "Attendance_Percent",
        "CGPA",
        "Placement_Status"
    ]],
    use_container_width=True
)
# ---------------- FOOTER ----------------
st.markdown("""
<br><hr>
<center>
    <p style='color:#52616b;'>
        Built using Python, Pandas, Matplotlib, Seaborn, Plotly and Streamlit
    </p>
</center>
""", unsafe_allow_html=True)