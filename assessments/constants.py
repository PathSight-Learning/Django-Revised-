# === Top-level Paths ===
P1 = "Software & Systems Development"
P2 = "Data, AI & Intelligence"
P3 = "Cybersecurity & Infrastructure"
P4 = "Research, Theory & Emerging Tech"

ALL_PATHS = [P1, P2, P3, P4]

# Stage 1A: Uniform questions (exactly as provided).
# Each option maps to a tuple (P1, P2, P3, P4) deltas.
STAGE1_UNIFORM = [
    {
        "key": "work_env",
        "prompt": "Work Environment Preference: Do you prefer working independently or as part of a collaborative team?",
        "type": "single",
        "options": [
            ("A) Independently",       {P1:1, P2:1, P3:2, P4:3}),
            ("B) Collaborative Team",  {P1:3, P2:2, P3:2, P4:1}),
            ("C) A mix of both",       {P1:2, P2:2, P3:2, P4:2}),
        ],
    },
    {
        "key": "problem_style",
        "prompt": "Problem-Solving Style: When faced with a complex problem, do you prefer to:",
        "type": "single",
        "options": [
            ("A) Break it into smaller parts",               {P1:3, P2:2, P3:2, P4:2}),
            ("B) Big-picture holistic solutions",            {P1:2, P2:2, P3:1, P4:3}),
            ("C) Experiment until something works",          {P1:2, P2:2, P3:2, P4:2}),
        ],
    },
    {
        "key": "learning_style",
        "prompt": "Learning Style: How do you prefer to learn new technologies or concepts?",
        "type": "single",
        "options": [
            ("A) Docs & tutorials",      {P1:3, P2:2, P3:2, P4:2}),
            ("B) Hands-on projects",     {P1:3, P2:2, P3:2, P4:1}),
            ("C) Workshops & lectures",  {P1:1, P2:2, P3:2, P4:3}),
        ],
    },
    {
        "key": "tech_interest",
        "prompt": "Technical Interests: Which areas interest you most? (Choose up to two)",
        "type": "multi_max2",
        "options": [
            ("A) Software Development",              {P1:3, P2:1, P3:1, P4:1}),
            ("B) Data Analysis and Machine Learning",{P1:1, P2:3, P3:1, P4:1}),
            ("C) Cybersecurity",                     {P1:1, P2:1, P3:3, P4:1}),
            ("D) Research and Innovation",           {P1:1, P2:1, P3:1, P4:3}),
        ],
    },
    {
        "key": "skill_assessment",
        "prompt": "Skill Assessment: Which skills do you excel at? (Choose up to two)",
        "type": "multi_max2",
        "options": [
            ("A) Programming",        {P1:3, P2:2, P3:2, P4:2}),
            ("B) Data Analysis",      {P1:1, P2:3, P3:1, P4:1}),
            ("C) Problem-Solving",    {P1:2, P2:2, P3:2, P4:3}),
            ("D) Communication",      {P1:2, P2:2, P3:1, P4:2}),
        ],
    },
    {
        "key": "career_values",
        "prompt": "Career Values: What is most important to you in a career?",
        "type": "single",
        "options": [
            ("A) High Salary",             {P1:3, P2:2, P3:2, P4:1}),
            ("B) Intellectual Stimulation",{P1:1, P2:2, P3:2, P4:3}),
            ("C) Positive Impact",         {P1:1, P2:2, P3:3, P4:2}),
            ("D) Job Security",            {P1:2, P2:2, P3:3, P4:2}),
        ],
    },
    {
        "key": "rapid_change",
        "prompt": "Tolerance for Rapid Change: Constantly adapting to new tools & tech?",
        "type": "single",
        "options": [
            ("A) Love it",          {P1:3, P2:3, P3:2, P4:3}),
            ("B) Neutral",          {P1:2, P2:2, P3:2, P4:2}),
            ("C) Prefer stability", {P1:1, P2:1, P3:3, P4:1}),
        ],
    },
    {
        "key": "deadlines",
        "prompt": "Deadline Pressure: Do you work best…",
        "type": "single",
        "options": [
            ("A) Under tight deadlines", {P1:3, P2:2, P3:3, P4:1}),
            ("B) Flexible timelines",    {P1:1, P2:2, P3:1, P4:3}),
            ("C) Either is fine",        {P1:2, P2:2, P3:2, P4:2}),
        ],
    },
    {
        "key": "emerging_tech",
        "prompt": "Openness to Emerging Tech: Excited to work in experimental/bleeding-edge areas?",
        "type": "single",
        "options": [
            ("A) Very excited",       {P1:2, P2:2, P3:2, P4:3}),
            ("B) Interested if relevant", {P1:3, P2:2, P3:2, P4:2}),
            ("C) Prefer proven tech", {P1:2, P2:2, P3:3, P4:1}),
        ],
    },
    {
        "key": "hands_on_vs_concept",
        "prompt": "Hands-On vs. Conceptual: Do you prefer building tangible products or developing theories?",
        "type": "single",
        "options": [
            ("A) Building products",  {P1:3, P2:2, P3:2, P4:1}),
            ("B) Theoretical concepts",{P1:1, P2:1, P3:1, P4:3}),
            ("C) A balance of both",  {P1:2, P2:2, P3:2, P4:2}),
        ],
    },
]

# Stage 1B: Path-specific question sets (used to refine top2).
# Each answer credits ONLY its respective path (to break ties fairly).
PATH_SPECIFIC = {
    P1: [  # Software & Systems Development
        {
            "key": "p1_dev_focus",
            "prompt": "Development Focus: UI (Frontend) or underlying logic (Backend)?",
            "type": "single",
            "options": [
                ("A) User Interfaces (Frontend)", {"Frontend Development": 3}),
                ("B) Underlying Logic (Backend)", {"Backend Development": 3}),
                ("C) Both (Full-Stack)",          {"Frontend Development": 2, "Backend Development": 2}),
            ],
        },
        {
            "key": "p1_platform",
            "prompt": "Platform Preference: web, mobile, or desktop?",
            "type": "single",
            "options": [
                ("A) Web",    {"Full-Stack Development": 2, "Frontend Development": 2, "Backend Development": 1}),
                ("B) Mobile", {"Mobile App Development": 3}),
                ("C) Desktop",{"Backend Development": 1, "Full-Stack Development": 1}),
            ],
        },
        {
            "key": "p1_automation",
            "prompt": "Automation/DevOps interest?",
            "type": "single",
            "options": [
                ("A) Yes",     {"DevOps & Infrastructure": 3}),
                ("B) No",      {}),
                ("C) Somewhat",{"DevOps & Infrastructure": 1}),
            ],
        },
    ],
    P2: [  # Data, AI & Intelligence
        {
            "key": "p2_data_focus",
            "prompt": "Data Focus: analyze existing data vs build predictive models?",
            "type": "single",
            "options": [
                ("A) Analyzing Existing Data", {"Data Science": 3, "Business Intelligence (BI)": 2}),
                ("B) Predictive Models",       {"Machine Learning & AI": 3}),
                ("C) Both",                    {"Data Science": 2, "Machine Learning & AI": 2}),
            ],
        },
        {
            "key": "p2_data_type",
            "prompt": "Data Type Preference: structured or unstructured?",
            "type": "single",
            "options": [
                ("A) Structured",   {"Business Intelligence (BI)": 2, "Data Engineering": 2}),
                ("B) Unstructured", {"Natural Language Processing (NLP)": 2, "Machine Learning & AI": 2}),
                ("C) Both",         {"Data Engineering": 1, "Data Science": 1, "Machine Learning & AI": 1}),
            ],
        },
        {
            "key": "p2_biz_interest",
            "prompt": "Use data to solve business problems and improve decisions?",
            "type": "single",
            "options": [
                ("A) Yes",     {"Business Intelligence (BI)": 3}),
                ("B) No",      {}),
                ("C) Somewhat", {"Business Intelligence (BI)": 1}),
            ],
        },
    ],
    P3: [  # Cybersecurity & Infrastructure
        {
            "key": "p3_sec_focus",
            "prompt": "Security Focus: external threats vs networks/cloud?",
            "type": "single",
            "options": [
                ("A) External Threats (Cybersecurity)",           {"Cybersecurity": 3}),
                ("B) Networks & Cloud Security",                  {"Network & Cloud Security": 3}),
                ("C) Both",                                       {"Cybersecurity": 2, "Network & Cloud Security": 2}),
            ],
        },
        {
            "key": "p3_cloud_manage",
            "prompt": "Interested in managing cloud computing environments?",
            "type": "single",
            "options": [
                ("A) Yes",     {"Cloud Computing & Infrastructure": 3}),
                ("B) No",      {}),
                ("C) Somewhat", {"Cloud Computing & Infrastructure": 1}),
            ],
        },
        {
            "key": "p3_blockchain",
            "prompt": "Interested in blockchain/Web3 technologies?",
            "type": "single",
            "options": [
                ("A) Yes",     {"Blockchain & Web3": 3}),
                ("B) No",      {}),
                ("C) Somewhat", {"Blockchain & Web3": 1}),
            ],
        },
    ],
    P4: [  # Research, Theory & Emerging Tech
        {
            "key": "p4_research_focus",
            "prompt": "Research Focus: theoretical research vs practical applications?",
            "type": "single",
            "options": [
                ("A) Theoretical Research", {"Academia/Research": 3, "Quantum Computing": 1}),
                ("B) Practical Applications", {"Human-Computer Interaction (HCI)": 2, "Computer Vision": 1, "Robotics": 1}),
                ("C) Both", {"Academia/Research": 1, "HCI": 1, "Computer Vision": 1, "Robotics": 1}),
            ],
        },
        {
            "key": "p4_hci_interest",
            "prompt": "Interested in designing user interfaces and experiences?",
            "type": "single",
            "options": [
                ("A) Yes", {"Human-Computer Interaction (HCI)": 3}),
                ("B) No", {}),
                ("C) Somewhat", {"Human-Computer Interaction (HCI)": 1}),
            ],
        },
        {
            "key": "p4_emerging_combo",
            "prompt": "Interested in robotics or quantum computing?",
            "type": "single",
            "options": [
                ("A) Robotics", {"Robotics": 3}),
                ("B) Quantum Computing", {"Quantum Computing": 3}),
                ("C) Neither", {}),
            ],
        },
    ],
}

# Stage 2: Subfield identification (present only for the final winning path).
# (We reuse the same question structures above but display only the set for the winning path.)
SUBFIELD_QUESTION_SETS = PATH_SPECIFIC  # identical content; Stage 2 uses only one path set

# Friendly label → slug mapping for storage/URL use
SUBFIELD_SLUGS = {
    "Frontend Development": "frontend",
    "Backend Development": "backend",
    "Full-Stack Development": "fullstack",
    "Mobile App Development": "mobile",
    "DevOps & Infrastructure": "devops",

    "Data Science": "datascience",
    "Machine Learning & AI": "mlai",
    "Data Engineering": "dataeng",
    "Business Intelligence (BI)": "bi",
    "Natural Language Processing (NLP)": "nlp",

    "Cybersecurity": "cybersec",
    "Network & Cloud Security": "netcloudsec",
    "Cloud Computing & Infrastructure": "cloudinfra",
    "Blockchain & Web3": "blockchain",

    "Computer Vision": "cv",
    "Human-Computer Interaction (HCI)": "hci",
    "Robotics": "robotics",
    "Quantum Computing": "quantum",
    "Academia/Research": "academia",
}