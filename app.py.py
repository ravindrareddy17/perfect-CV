import streamlit as st
from datetime import datetime

# --- Configuration & Styling (Graphics/Visuals) ---
# Set the page configuration for better aesthetics and wide mode
st.set_page_config(
    page_title="Professional CV Builder Pro",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Professional Look and Graphics
custom_css = """
<style>
    /* Main container styling */
    .stApp {
        background-color: #f7f9fb; /* Light background */
        color: #333333;
    }
    /* Title and Header */
    .st-emotion-cache-1jm692j { /* Streamlit title class (may vary by Streamlit version) */
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #1a73e8; /* Google Blue */
        font-weight: 700;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a73e8, #0b4f9e); /* Blue Gradient */
        color: white;
        padding-top: 2rem;
    }
    [data-testid="stSidebar"] .stButton>button {
        background-color: white !important;
        color: #1a73e8 !important;
        border: none;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: 0.3s;
    }
    [data-testid="stSidebar"] .stButton>button:hover {
        background-color: #eee !important;
        transform: translateY(-2px);
    }
    /* Section Headers */
    h2 {
        color: #0b4f9e;
        border-bottom: 2px solid #1a73e8;
        padding-bottom: 5px;
        margin-top: 20px;
    }
    /* Input fields/Text Areas */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 8px;
        border: 1px solid #ddd;
        padding: 10px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    /* Success/Message Boxes */
    .st-emotion-cache-1c9ab2w { /* st.success/st.info component style - may vary across versions */
        border-left: 5px solid #1a73e8;
        background-color: #e8f0fe;
        color: #1a73e8;
        border-radius: 8px;
    }
    /* Card-like structure for the CV Preview */
    .cv-preview-card {
        padding: 30px;
        border-radius: 12px;
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.05), 0 6px 6px rgba(0, 0, 0, 0.03);
        background-color: white;
        margin-top: 20px;
    }
    /* Download button styling - Adjusted for Streamlit component */
    .stDownloadButton > button {
        background-color: #28a745 !important; /* Green for download */
        color: white !important;
        border-radius: 8px !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
        box-shadow: 0 4px 8px rgba(40, 167, 69, 0.3) !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)


# --- Firebase Placeholder Functions ---
# NOTE: In a real-world scenario, you would integrate a Python Firebase SDK (e.g., firebase-admin)
# here to connect to Firestore and handle persistent user data.

def save_cv_to_db(cv_data):
    """Simulates saving the CV data to Firestore using st.session_state."""
    if 'history' not in st.session_state:
        st.session_state.history = []

    save_item = {
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'id': len(st.session_state.history) + 1,
        'name': cv_data.get("personal_info", {}).get("name", "Untitled CV"),
        'data': cv_data
    }
    st.session_state.history.append(save_item)
    return True  # Return success indicator

def load_history_from_db():
    """Simulates loading the CV history from Firestore."""
    return st.session_state.get('history', [])


# --- Session State Initialization ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'login'
if 'cv_data' not in st.session_state:
    st.session_state.cv_data = {
        "personal_info": {},
        "summary": "",
        "experience": [],
        "education": [],
        "skills": [],
        "projects": []
    }
if 'history' not in st.session_state:
    # This list will hold past CV data for the current session
    st.session_state.history = []


# --- CV Generation Functions ---
def generate_markdown_cv(data):
    """Generates a professional Markdown-formatted CV from the data."""
    p = data.get("personal_info", {})

    # Start CV Document
    markdown = f"""
<div class="cv-preview-card">

# {p.get('name', 'Applicant Name')}
**{p.get('title', 'Professional Title')}**

| 📧 Email | 📞 Phone | 🔗 LinkedIn | 🌐 Portfolio |
| :--- | :--- | :--- | :--- |
| {p.get('email', 'N/A')} | {p.get('phone', 'N/A')} | [{p.get('linkedin', 'N/A')}]({p.get('linkedin', '#')}) | [{p.get('portfolio', 'N/A')}]({p.get('portfolio', '#')}) |

---

## 🎯 Professional Summary
{data.get('summary', 'A concise, compelling summary of your professional background and career goals.')}

---

## 💼 Experience

"""
    # Experience
    if data.get("experience"):
        for exp in data["experience"]:
            markdown += f"""
### {exp.get('title', 'Job Title')} @ {exp.get('company', 'Company Name')}
*{exp.get('start_date', '')} - {exp.get('end_date', 'Present')}* | {exp.get('location', 'Location')}

* {exp.get('description', 'Key achievements and responsibilities.')}

"""
    else:
        markdown += "*(No experience added yet.)*\n\n"

    markdown += "---"

    # Education
    markdown += "\n## 🎓 Education\n"
    if data.get("education"):
        for edu in data["education"]:
            markdown += f"""
### {edu.get('degree', 'Degree Name')}
*{edu.get('institution', 'Institution')}* | {edu.get('start_date', '')} - {edu.get('end_date', '')}

* Grade/GPA: {edu.get('gpa', 'N/A')}

"""
    else:
        markdown += "*(No education added yet.)*\n\n"
    
    markdown += "---"

    # Skills
    markdown += "\n## 🛠️ Skills\n"
    if data.get("skills"):
        skills_str = " | ".join(data["skills"])
        markdown += f"**Core Competencies:** {skills_str}\n\n"
    else:
        markdown += "*(No skills added yet.)*\n\n"

    markdown += "---"

    # Projects
    markdown += "\n## 🚀 Projects\n"
    if data.get("projects"):
        for proj in data["projects"]:
            markdown += f"""
### {proj.get('title', 'Project Title')}
*{proj.get('link', 'N/A')}*

* {proj.get('description', 'Description of project, impact, and technology used.')}

"""
    else:
        markdown += "*(No projects added yet.)*\n\n"
    
    # End CV Document
    markdown += "</div>"
    
    return markdown


# --- Main Pages ---
def login_page():
    st.title("🔑 CV Builder Login")
    st.subheader("Professional Login/Registration")

    st.info("👋 Welcome! For this demonstration, enter any username and password to proceed.")

    with st.form("login_form"):
        username = st.text_input("Username (e.g., 'Ravindra')", key="login_user")
        password = st.text_input("Password (any value)", type="password", key="login_pass")
        submit_button = st.form_submit_button("Log In / Start Building 🚀")

        if submit_button:
            if username and password:
                # Simple session-based login simulation
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.current_page = 'builder'
                st.rerun()
            else:
                st.error("Please enter both a username and password.")

    st.markdown("""
    ---
    **Note on Persistence:** In a production environment, this step would securely authenticate a user and fetch their saved CVs from a database like Firestore.
    """)


def how_to_build_page():
    st.title("💡 How to Build an Impactful CV")
    st.subheader("Your Guide to Professional Resume Writing")

    st.image("https://placehold.co/800x200/2980b9/ffffff?text=CV+Builder+Pro+Guide+Visual", use_column_width=True)

    st.markdown("""
    ---
    A CV (Curriculum Vitae) is a living document that needs to be tailored for every job application.
    """)

    st.markdown("## 1. Personal Information & Branding")
    st.info("✅ **Tip:** Use a professional email address and include a link to your LinkedIn and, if applicable, a professional portfolio (e.g., GitHub, Behance).")
    st.markdown("""
    * **Full Name & Title:** Your name should be the largest text. Add a concise, professional title (e.g., "Senior Full Stack Developer", "Marketing Strategist").
    * **Contact Details:** Phone, Email, Location (City, State/Country).
    * **Links:** LinkedIn, GitHub/Portfolio.
    """)

    st.markdown("## 2. Professional Summary (The Hook)")
    st.warning("⚠️ **Focus:** This must be 3-5 lines MAX. It should quickly highlight your best skills, years of experience, and career objective.")
    st.markdown("""
    * **Format:** Start with an adjective (e.g., "Highly motivated...", "Results-driven...").
    * **Keywords:** Use keywords from the job description you are applying for.
    * **Value:** State what value you bring to a new company.
    """)

    st.markdown("## 3. Experience (Quantify Everything)")
    st.info("📈 **Key:** Don't list duties; list achievements. Use the **Action Verb + Task + Result (with numbers)** formula.")
    st.markdown("""
    * **Structure:** Job Title, Company, Dates, Location.
    * **Bullet Points:** Start each bullet with a strong action verb (e.g., *Led*, *Developed*, *Managed*, *Increased*).
    * **Metrics:** Instead of "Responsible for social media," write "Increased user engagement by **45%** across 3 social platforms over **6 months**."
    """)

    st.markdown("## 4. Skills (Technical & Soft)")
    st.markdown("""
    * **Hard Skills:** Programming languages, software, tools (e.g., Python, SQL, Tableau, Figma).
    * **Soft Skills:** Communication, leadership, problem-solving.
    * **Grouping:** Group skills logically (e.g., Languages, Frameworks, Databases).
    """)


def cv_history_page():
    username = st.session_state.get('username', 'Guest')
    st.title("🗂️ CV Submission History")
    st.subheader(f"Saved CVs for User: {username}")
    
    st.warning("🔒 **Current Session Data:** This list shows CVs saved during your current session. In a real-world app, this data would be fetched from Firestore and would persist across logins.")

    history = load_history_from_db()

    if not history:
        st.info("No CVs have been saved in this session yet. Go to the 'CV Builder' tab to create one!")
        return

    st.markdown("---")
    
    for item in reversed(history):
        expander_title = f"**#{item['id']}** | **{item['name']}** | *Saved: {item['timestamp']}*"
        with st.expander(expander_title):
            st.markdown("### Preview")
            st.markdown(generate_markdown_cv(item['data']), unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Re-loading CV data button
                if st.button(f"Load to Builder 🔄", key=f"load_{item['id']}"):
                    st.session_state.cv_data = item['data']
                    st.session_state.current_page = 'builder'
                    st.success(f"CV '{item['name']}' loaded successfully into the builder! Navigate to 'CV Builder' to edit.")
                    st.rerun()

            with col2:
                # Use st.download_button for a better, native Streamlit UI experience
                markdown_content = generate_markdown_cv(item['data'])
                st.download_button(
                    label="Download CV ⬇️",
                    data=markdown_content.encode('utf-8'),
                    file_name=f"{item['name'].replace(' ', '_')}_{item['id']}.md",
                    mime="text/markdown",
                    key=f"download_hist_{item['id']}"
                )


def cv_builder_page():
    st.title("✍️ Professional CV Builder")
    st.subheader("Fill the sections to generate your high-impact resume.")
    
    st.info("📝 All inputs are saved automatically to the builder for the current session. Click 'Save to History' to save a version.")
    
    # --- Form Structure using tabs ---
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👤 Personal Info", 
        "⭐ Summary", 
        "💼 Experience", 
        "🎓 Education & Skills", 
        "🚀 Projects & Preview"
    ])
    
    # 1. Personal Info
    with tab1:
        st.header("Personal & Contact Information")
        st.session_state.cv_data["personal_info"]["name"] = st.text_input(
            "Full Name",
            value=st.session_state.cv_data["personal_info"].get("name", ""),
            key="name"
        )
        st.session_state.cv_data["personal_info"]["title"] = st.text_input(
            "Desired Professional Title",
            value=st.session_state.cv_data["personal_info"].get("title", ""),
            key="title"
        )
        st.session_state.cv_data["personal_info"]["email"] = st.text_input(
            "Email",
            value=st.session_state.cv_data["personal_info"].get("email", ""),
            key="email"
        )
        
        st.session_state.cv_data["personal_info"]["phone"] = st.text_input(
            "Phone Number",
            value=st.session_state.cv_data["personal_info"].get("phone", ""),
            key="phone"
        )
        
        st.session_state.cv_data["personal_info"]["linkedin"] = st.text_input(
            "LinkedIn URL",
            value=st.session_state.cv_data["personal_info"].get("linkedin", "https://linkedin.com/in/"),
            key="linkedin"
        )
        st.session_state.cv_data["personal_info"]["portfolio"] = st.text_input(
            "Portfolio/GitHub URL",
            value=st.session_state.cv_data["personal_info"].get("portfolio", "https://github.com/"),
            key="portfolio"
        )

    # 2. Summary
    with tab2:
        st.header("Professional Summary")
        st.session_state.cv_data["summary"] = st.text_area(
            "Write a concise, high-impact summary (max ~5 lines):",
            value=st.session_state.cv_data.get("summary", ""),
            height=150,
            key="summary",
            help="Focus on achievements, core skills, and career goals. Use strong action verbs."
        )

    # 3. Experience
    with tab3:
        st.header("Work Experience")
        
        # Add a new experience entry button
        if st.button("➕ Add New Experience", key="add_exp_btn"):
            st.session_state.cv_data["experience"].append({
                "title": "", "company": "", "location": "", "start_date": "", "end_date": "", "description": ""
            })

        # Iterate over experience entries
        for i, exp in enumerate(st.session_state.cv_data["experience"]):
            with st.expander(f"**Experience #{i+1}: {exp.get('title', 'New Role') if exp.get('title') else 'New Role'}**", expanded=True):
                exp['title'] = st.text_input("Job Title", value=exp['title'], key=f"exp_title_{i}")
                exp['company'] = st.text_input("Company Name", value=exp['company'], key=f"exp_company_{i}")
                exp['location'] = st.text_input("Location", value=exp['location'], key=f"exp_location_{i}")
                
                col_exp_date1, col_exp_date2 = st.columns(2)
                with col_exp_date1:
                    exp['start_date'] = st.text_input("Start Date (MM/YYYY)", value=exp['start_date'], key=f"exp_start_{i}")
                with col_exp_date2:
                    exp['end_date'] = st.text_input("End Date (MM/YYYY or 'Present')", value=exp['end_date'], key=f"exp_end_{i}")
                
                exp['description'] = st.text_area(
                    "Key Achievements/Responsibilities (Use bullet points format, quantify results!)",
                    value=exp['description'],
                    key=f"exp_desc_{i}",
                    height=100
                )

                if st.button("🗑️ Remove this Entry", key=f"remove_exp_{i}"):
                    st.session_state.cv_data["experience"].pop(i)
                    st.rerun()
    
    # 4. Education & Skills
    with tab4:
        st.header("Education")
            
        if st.button("➕ Add New Education", key="add_edu_btn"):
            st.session_state.cv_data["education"].append({
                "degree": "", "institution": "", "gpa": "", "start_date": "", "end_date": ""
            })

        for i, edu in enumerate(st.session_state.cv_data["education"]):
            with st.expander(f"**Education #{i+1}: {edu.get('degree', 'New Degree') if edu.get('degree') else 'New Degree'}**", expanded=True):
                edu['degree'] = st.text_input("Degree/Certification", value=edu['degree'], key=f"edu_degree_{i}")
                edu['institution'] = st.text_input("Institution Name", value=edu['institution'], key=f"edu_inst_{i}")
                edu['gpa'] = st.text_input("Grade/GPA (Optional)", value=edu['gpa'], key=f"edu_gpa_{i}")
                
                col_edu_date1, col_edu_date2 = st.columns(2)
                with col_edu_date1:
                    edu['start_date'] = st.text_input("Start Date (MM/YYYY)", value=edu['start_date'], key=f"edu_start_{i}")
                with col_edu_date2:
                    edu['end_date'] = st.text_input("End Date (MM/YYYY)", value=edu['end_date'], key=f"edu_end_{i}")
                
                if st.button("🗑️ Remove this Education", key=f"remove_edu_{i}"):
                    st.session_state.cv_data["education"].pop(i)
                    st.rerun()

        st.markdown("---")
        st.header("Core Skills")
        
        # Skills input as a comma-separated list
        skills_input = ", ".join(st.session_state.cv_data.get("skills", []))
        new_skills_input = st.text_area(
            "Enter your skills, separated by commas (e.g., Python, SQL, Project Management, Agile)",
            value=skills_input,
            key="skills_input"
        )
        # Update skills list from input
        st.session_state.cv_data["skills"] = [s.strip() for s in new_skills_input.split(',') if s.strip()]


    # 5. Projects & Preview
    with tab5:
        st.header("Personal Projects (Optional but Recommended)")
            
        if st.button("➕ Add New Project", key="add_proj_btn"):
            st.session_state.cv_data["projects"].append({
                "title": "", "link": "", "description": ""
            })
            
        for i, proj in enumerate(st.session_state.cv_data["projects"]):
            with st.expander(f"**Project #{i+1}: {proj.get('title', 'New Project') if proj.get('title') else 'New Project'}**", expanded=False):
                proj['title'] = st.text_input("Project Name", value=proj['title'], key=f"proj_title_{i}")
                proj['link'] = st.text_input("Live/Repo Link (URL)", value=proj['link'], key=f"proj_link_{i}")
                proj['description'] = st.text_area(
                    "Description and Technologies Used",
                    value=proj['description'],
                    key=f"proj_desc_{i}",
                    height=80
                )
                if st.button("🗑️ Remove this Project", key=f"remove_proj_{i}"):
                    st.session_state.cv_data["projects"].pop(i)
                    st.rerun()
        
        st.markdown("---")
        st.header("Final CV Preview and Actions")
        
        # Display the generated CV
        st.markdown(generate_markdown_cv(st.session_state.cv_data), unsafe_allow_html=True)
        
        st.markdown("---")
        
        col_save, col_download = st.columns([1, 1])

        with col_save:
            if st.button("💾 Save to History", key="save_history_btn"):
                if st.session_state.cv_data["personal_info"].get("name"):
                    save_cv_to_db(st.session_state.cv_data)
                    st.success("✅ CV Saved! Find it in the 'History' tab.")
                else:
                    st.error("❌ Please fill in your name in the 'Personal Info' tab before saving.")
        
        with col_download:
            # Using st.download_button for native UI styling
            final_cv_markdown = generate_markdown_cv(st.session_state.cv_data)
            st.download_button(
                label="Download Final CV ⬇️",
                data=final_cv_markdown.encode('utf-8'),
                file_name="professional_cv.md",
                mime="text/markdown",
                use_container_width=True
            )


# --- Main Application Logic ---
def main_app():
    # --- Sidebar for Navigation ---
    with st.sidebar:
        st.markdown("## 🧭 Navigation")
        
        # Determine the user's role/username for display
        username_display = st.session_state.get('username', 'Guest')
        st.success(f"User: **{username_display}**")
        st.markdown("---")
        
        # Navigation buttons
        if st.button("✍️ CV Builder", use_container_width=True, key="nav_builder"):
            st.session_state.current_page = 'builder'
        if st.button("🗂️ History", use_container_width=True, key="nav_history"):
            st.session_state.current_page = 'history'
        if st.button("💡 How-To Guide", use_container_width=True, key="nav_howto"):
            st.session_state.current_page = 'howto'
        st.markdown("---")
        if st.button("🚪 Logout", use_container_width=True, key="nav_logout"):
            st.session_state.logged_in = False
            st.session_state.current_page = 'login'
            st.session_state.cv_data = {
                "personal_info": {}, "summary": "", "experience": [], 
                "education": [], "skills": [], "projects": []
            }
            # Clear session history on logout
            st.session_state.history = []
            st.rerun()

        # Creator Credit
        st.markdown(f"""
        <div style="padding-top: 50px; text-align: center; color: #bbbbbb; font-size: 10px;">
        Created by<br>**RAVINDRA REDDY with visualls**
        </div>
        """, unsafe_allow_html=True)

    # --- Page Router ---
    if st.session_state.current_page == 'builder':
        cv_builder_page()
    elif st.session_state.current_page == 'history':
        cv_history_page()
    elif st.session_state.current_page == 'howto':
        how_to_build_page()


# --- Application Entry Point ---
if not st.session_state.logged_in:
    login_page()
else:
    main_app()
