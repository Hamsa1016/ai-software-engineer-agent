import streamlit as st
from dotenv import load_dotenv
import os
import zipfile
import PyPDF2

# Load environment variables
load_dotenv()

# Import agents
from agents.planner_agent import planner_agent
from agents.frontend_agent import frontend_agent
from agents.backend_agent import backend_agent
from agents.readme_agent import readme_agent
from agents.debug_agent import debug_agent
from agents.explain_agent import explain_agent
from agents.api_doc_agent import api_doc_agent

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Software Engineer Agent",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #


st.markdown("""
<style>

textarea {
    border-radius: 18px !important;
    font-size: 16px !important;
    background-color: #262730 !important;
    color: white !important;
}

.stFileUploader {
    margin-top: -120px;
    margin-left: 800px;
    width: 120px;
}

/* Normal Buttons */
.stButton>button {
    border-radius: 12px;
    height: 30px;
    width: 220px;
    font-size: 18px;
}

/* Download Buttons */
.stDownloadButton > button {
    width: 220px !important;
    height: 30px !important;
    border-radius: 12px !important;
    font-size: 18px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.title("AI Software Engineer Agent")

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("AI Settings")

tech_stack = st.sidebar.selectbox(
    "Choose Frontend",
    ["React", "Next.js", "Vue"]
)

backend_choice = st.sidebar.selectbox(
    "Choose Backend",
    ["FastAPI", "Node.js"]
)

database_choice = st.sidebar.selectbox(
    "Database",
    ["MongoDB", "PostgreSQL"]
)

project_type = st.sidebar.selectbox(
    "Project Type",
    [
        "SaaS App",
        "AI Tool",
        "Dashboard",
        "E-Commerce",
        "Portfolio",
        "CRM"
    ]
)

# ---------------- METRICS ---------------- #

metric1, metric2, metric3, metric4, metric5= st.columns(5)

metric1.metric("Agents", "6")
metric2.metric("Frontend", tech_stack)
metric3.metric("Backend", backend_choice)
metric4.metric("Database", database_choice)
metric5.metric("Project Type", project_type)
# ---------------- MEMORY ---------------- #

os.makedirs("memory", exist_ok=True)

if os.path.exists("memory/history.txt"):

    with open("memory/history.txt", "r", encoding="utf-8") as f:
        history = f.read()

    st.sidebar.subheader("Previous Prompts")
    st.sidebar.text(history)

# ---------------- INPUT AREA ---------------- #

# ---------------- INPUT AREA ---------------- #

prompt = st.text_area(
    "",
    height=110,
    placeholder="Describe your AI project idea...",
    label_visibility="collapsed"
)

uploaded_file = st.file_uploader(
    "",
    type=["txt", "pdf"],
    label_visibility="collapsed",
   
)

# ---------------- FILE CONTENT ---------------- #

file_content = ""

if uploaded_file is not None:

    # TXT FILE
    if uploaded_file.type == "text/plain":

        file_content = uploaded_file.read().decode("utf-8")

    # PDF FILE
    elif uploaded_file.type == "application/pdf":

        pdf_reader = PyPDF2.PdfReader(uploaded_file)

        for page in pdf_reader.pages:

            text = page.extract_text()

            if text:
                file_content += text

    st.success("Requirement document uploaded successfully!")

# ---------------- GENERATE BUTTON ---------------- #

if st.button("Generate Project"):

    # Save Prompt History
    with open("memory/history.txt", "a", encoding="utf-8") as f:

        f.write(prompt + "\n\n")

    # Spinner
    with st.spinner("AI Agents are generating your project..."):

        # -------- FINAL PROMPT -------- #

        final_prompt = f"""
User Prompt:
{prompt}

Uploaded Requirement Document:
{file_content}
"""

        # -------- MULTI AGENTS -------- #

        plan = planner_agent(final_prompt)

        frontend = frontend_agent(
            f"""
Frontend: {tech_stack}

Project Type:
{project_type}

Project:
{final_prompt}
"""
        )

        backend = backend_agent(
            f"""
Backend: {backend_choice}

Database:
{database_choice}

Project Type:
{project_type}

Project:
{final_prompt}
"""
        )

        readme = readme_agent(final_prompt)

        api_docs = api_doc_agent(backend)

        # -------- TABS -------- #

        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "Architecture",
            "Frontend",
            "Backend",
            "README",
            "API Docs"
        ])

        # -------- TAB 1 -------- #

        with tab1:

            with st.expander("View Full Architecture"):

                st.write(plan)

        # -------- TAB 2 -------- #

        with tab2:

            st.code(frontend, language="javascript")

        # -------- TAB 3 -------- #

        with tab3:

            if backend_choice == "FastAPI":
                st.code(backend, language="python")
            else:
                st.code(backend, language="javascript")

        # -------- TAB 4 -------- #

        with tab4:

            st.code(readme, language="markdown")

        # -------- TAB 5 -------- #

        with tab5:

            st.markdown(api_docs)

        # -------- CREATE FOLDERS -------- #

        os.makedirs("generated_projects/frontend", exist_ok=True)
        os.makedirs("generated_projects/backend", exist_ok=True)

        # -------- SAVE FRONTEND -------- #

        with open(
            "generated_projects/frontend/App.js",
            "w",
            encoding="utf-8"
        ) as f:

            f.write(frontend)

        # -------- SAVE BACKEND -------- #

        backend_file = (
            "generated_projects/backend/app.py"
            if backend_choice == "FastAPI"
            else "generated_projects/backend/server.js"
        )

        with open(
            backend_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(backend)

        # -------- SAVE README -------- #

        with open(
            "generated_projects/README.md",
            "w",
            encoding="utf-8"
        ) as f:

            f.write(readme)

        # -------- SAVE API DOCS -------- #

        with open(
            "generated_projects/API_DOCS.md",
            "w",
            encoding="utf-8"
        ) as f:

            f.write(api_docs)

        # -------- FULL OUTPUT -------- #

        full_output = f"""
PROJECT ARCHITECTURE

{plan}


FRONTEND CODE

{frontend}


BACKEND CODE

{backend}


README

{readme}


API DOCUMENTATION

{api_docs}
"""

        # -------- DOWNLOAD TEXT -------- #

        st.download_button(
            label="Download Project Code",
            data=full_output,
            file_name="generated_project.txt",
            mime="text/plain"
        )

        # -------- CREATE ZIP -------- #

        zip_path = "generated_projects.zip"

        with zipfile.ZipFile(zip_path, "w") as zipf:

            for root, dirs, files in os.walk("generated_projects"):

                for file in files:

                    file_path = os.path.join(root, file)

                    zipf.write(file_path)

        # -------- DOWNLOAD ZIP -------- #

        with open(zip_path, "rb") as f:

            st.download_button(
                "Download Full Project ZIP",
                f,
                file_name="generated_projects.zip"
            )

        # -------- EXPLAIN CODE -------- #

        if st.button("Explain Code"):

            explanation = explain_agent(frontend + backend)

            st.subheader("Code Explanation")

            st.write(explanation)

        # -------- DEBUG CODE -------- #

        if st.button("Debug Code"):

            debug_output = debug_agent(frontend + backend)

            st.subheader("Debug Suggestions")

            st.write(debug_output)

        # -------- SUCCESS -------- #

        st.success("Project generated successfully!")

        st.balloons()