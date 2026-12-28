
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StudyGen | AI Study Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #F7F8FC;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: #F9FAFB;
    }

    .brand {
        font-size: 28px;
        font-weight: 700;
        color: #FFFFFF;
        padding: 12px 0 4px 0;
    }

    .brand-subtitle {
        font-size: 12px;
        color: #9CA3AF;
        margin-bottom: 28px;
    }

    .main-title {
        font-size: 32px;
        font-weight: 700;
        color: #111827;
    }

    .main-subtitle {
        color: #6B7280;
        font-size: 15px;
        margin-bottom: 28px;
    }

    .metric-card {
        background: white;
        padding: 22px;
        border-radius: 12px;
        border: 1px solid #E5E7EB;
        min-height: 110px;
    }

    .metric-label {
        color: #6B7280;
        font-size: 13px;
    }

    .metric-value {
        color: #111827;
        font-size: 27px;
        font-weight: 700;
        margin-top: 8px;
    }

    .section-heading {
        font-size: 20px;
        font-weight: 600;
        color: #111827;
        margin-top: 24px;
        margin-bottom: 12px;
    }

    .tool-card {
        background: white;
        border: 1px solid #E5E7EB;
        border-radius: 12px;
        padding: 18px;
        min-height: 145px;
    }

    .tool-icon {
        font-size: 25px;
        margin-bottom: 8px;
    }

    .tool-title {
        color: #111827;
        font-weight: 600;
        font-size: 16px;
    }

    .tool-description {
        color: #6B7280;
        font-size: 13px;
        margin-top: 6px;
    }

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
}

div[data-testid="stMetricLabel"] {
    color: #6B7280 !important;
}

div[data-testid="stMetricLabel"] p {
    color: #6B7280 !important;
}

div[data-testid="stMetricValue"] {
    color: #111827 !important;
}

div[data-testid="stMetricValue"] div {
    color: #111827 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

if "uploaded_pdf" not in st.session_state:
    st.session_state.uploaded_pdf = None


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="brand">📚 StudyGen</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">AI-powered learning workspace</div>',
        unsafe_allow_html=True
    )

    st.markdown("### WORKSPACE")

    pages = [
        "Dashboard",
        "My Documents",
        "Study Workspace",
        "Generation History",
        "Settings"
    ]

    for page in pages:
        if st.button(
            page,
            key=f"nav_{page}",
            use_container_width=True
        ):
            st.session_state.current_page = page
            st.rerun()

    st.markdown("---")
    st.caption("StudyGen v1.0 | Academic Assistant")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------


if st.session_state.current_page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to StudyGen</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Turn your lecture PDFs into structured, exam-ready study material.'
        '</div>',
        unsafe_allow_html=True
    )

    # Dashboard metrics
    document_count = 1 if st.session_state.uploaded_pdf is not None else 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Documents Uploaded", document_count)

    with col2:
        st.metric("Study Materials Created", 0)

    with col3:
        st.metric("Quizzes Completed", 0)

    # PDF upload section
    st.markdown(
        '<div class="section-heading">Get Started</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Upload your lecture PDF to begin creating summaries, "
        "explanations, flashcards, quizzes and mock examinations."
    )

    uploaded_file = st.file_uploader(
        "Upload your lecture PDF",
        type=["pdf"],
        help="Select a PDF containing your lecture notes or study material."
    )

    if uploaded_file is not None:
        st.session_state.uploaded_pdf = uploaded_file

        st.success(f"Uploaded: {uploaded_file.name}")

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**File size:** {uploaded_file.size / 1024:.2f} KB")

        with col2:
            st.write("**File type:** PDF")

        st.caption(
            "PDF processing will be implemented in the next development stages."
        )

    # Study tools
    st.markdown(
        '<div class="section-heading">Study Tools</div>',
        unsafe_allow_html=True
    )

    tool_columns = st.columns(4)

    tools = [
        ("📝", "Smart Summary", "Generate concise, structured summaries."),
        ("💡", "Explain Simply", "Understand difficult concepts easily."),
        ("🗂️", "Flashcards", "Revise important concepts interactively."),
        ("🎯", "MCQ Quiz", "Test your knowledge with practice questions.")
    ]

    for column, tool in zip(tool_columns, tools):
        icon, title, description = tool

        with column:
            st.markdown(f"""
                <div class="tool-card">
                    <div class="tool-icon">{icon}</div>
                    <div class="tool-title">{title}</div>
                    <div class="tool-description">{description}</div>
                </div>
            """, unsafe_allow_html=True)

    # Mock examination
    st.markdown(
        '<div class="section-heading">Mock Examination</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Generate practice examination papers and answer keys "
        "based on your uploaded lecture material."
    )

    st.caption(
        "More features will become available as we build each module."
    )

# --------------------------------------------------
# OTHER PAGES - INITIAL PLACEHOLDERS
# --------------------------------------------------

elif st.session_state.current_page == "My Documents":

    st.title("My Documents")
    st.write("Your uploaded lecture PDFs will appear here.")

    if st.session_state.uploaded_pdf is not None:
        st.success(st.session_state.uploaded_pdf.name)
    else:
        st.info("No documents uploaded yet.")


elif st.session_state.current_page == "Study Workspace":

    st.title("Study Workspace")
    st.write("Your generated study materials will be available here.")

    if st.session_state.uploaded_pdf is None:
        st.warning("Upload a lecture PDF from the Dashboard to get started.")
    else:
        st.success(
            f"Selected document: {st.session_state.uploaded_pdf.name}"
        )


elif st.session_state.current_page == "Generation History":

    st.title("Generation History")
    st.info("Your generation history will be implemented in a later stage.")


elif st.session_state.current_page == "Settings":

    st.title("Settings")
    st.write("Application settings will be added as the project develops.")

    st.markdown("### Application Information")
    st.write("**Application:** StudyGen")
    st.write("**Version:** 1.0")
    st.write("**Framework:** Streamlit")
