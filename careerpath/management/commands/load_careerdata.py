# careerpaths/management/commands/load_careerdata.py
from django.core.management.base import BaseCommand
from careerpath.models import Field, Subfield, Skill, JobExample, LearningResource, RealWorldProject

FIELDS = [
    {
        "name": "Software & Systems Development",
        "focus": "Building, testing, and maintaining software or systems",
        "subfields": [
            {"name": "Frontend Development",
             "common_job_titles": ["Frontend Developer", "Web Developer"],
             "key_tools_skills": ["HTML/CSS", "JavaScript", "React", "Vue"]},
            {"name": "Backend Development",
             "common_job_titles": ["Backend Developer", "API Developer"],
             "key_tools_skills": ["Python", "Java", "Node.js", "SQL", "REST"]},
            {"name": "Full-Stack Development",
             "common_job_titles": ["Full-Stack Developer"],
             "key_tools_skills": ["Combination of frontend + backend"]},
            {"name": "Mobile App Development",
             "common_job_titles": ["iOS Developer", "Android Developer"],
             "key_tools_skills": ["Swift", "Kotlin", "Flutter", "React Native"]},
            {"name": "DevOps & Infrastructure",
             "common_job_titles": ["DevOps Engineer", "Site Reliability Engineer (SRE)"],
             "key_tools_skills": ["Docker", "Kubernetes", "CI/CD", "AWS"]},
        ],
        "jobs": [
            {
                "title": "Full Stack Developer",
                "description": "Design and build both frontend and backend, databases, APIs, and deployment.",
                "key_skills": [
                    "HTML/CSS","JavaScript","React","Angular","Node.js","Django","SQL","REST","Git"
                ],
                "learning_resources": [
                    {"name": "Full Stack Open", "url": "https://fullstackopen.com/en/"},
                    {"name": "freeCodeCamp", "url": "https://www.freecodecamp.org/learn/"},
                    {"name": "The Odin Project", "url": "https://www.theodinproject.com/paths/full-stack-javascript"}
                ],
                "real_world_projects": [
                    "Blog platform with auth",
                    "Task manager with real-time updates",
                    "REST API for to-do list"
                ],
            }
        ],
    },
    {
        "name": "Data, AI & Intelligence",
        "focus": "Building systems that analyze data or simulate intelligence",
        "subfields": [
            {"name": "Data Science",
             "common_job_titles": ["Data Scientist", "Data Analyst"],
             "key_tools_skills": ["Python", "Pandas", "SQL", "Jupyter", "Tableau"]},
            {"name": "Machine Learning & AI",
             "common_job_titles": ["ML Engineer", "AI Researcher"],
             "key_tools_skills": ["scikit-learn", "TensorFlow", "PyTorch"]},
            {"name": "Data Engineering",
             "common_job_titles": ["Data Engineer", "ETL Developer"],
             "key_tools_skills": ["Spark", "Hadoop", "Airflow", "SQL"]},
            {"name": "Business Intelligence (BI)",
             "common_job_titles": ["BI Analyst", "Analytics Consultant"],
             "key_tools_skills": ["Power BI", "Looker", "Excel"]},
            {"name": "Natural Language Processing",
             "common_job_titles": ["NLP Engineer", "Computational Linguist"],
             "key_tools_skills": ["spaCy", "NLTK", "HuggingFace"]},
        ],
        "jobs": [
            {
                "title": "Machine Learning Engineer",
                "description": "Build, deploy, and scale ML models with solid data+math foundations.",
                "key_skills": [
                    "NumPy","Pandas","scikit-learn","PyTorch","TensorFlow",
                    "Feature engineering","Linear algebra","Probability","Git","Docker","APIs"
                ],
                "learning_resources": [
                    {"name": "fast.ai", "url": "https://course.fast.ai/"},
                    {"name": "Andrew Ng ML", "url": "https://www.coursera.org/learn/machine-learning"},
                    {"name": "Kaggle Competitions", "url": "https://www.kaggle.com/competitions"},
                ],
                "real_world_projects": ["Spam detector","House price predictor","Image classifier"],
            }
        ],
    },
    {
        "name": "Cybersecurity & Infrastructure",
        "focus": "Defend systems, networks, and cloud; test and harden security.",
        "subfields": [
            {"name": "Cybersecurity",
             "common_job_titles": ["Security Analyst", "Penetration Tester"],
             "key_tools_skills": ["Kali Linux", "Wireshark", "Burp Suite"]},
            {"name": "Network & Cloud Security",
             "common_job_titles": ["Network Security Engineer"],
             "key_tools_skills": ["AWS/Azure security tools", "VPN", "Firewalls"]},
            {"name": "Cloud Computing & Infrastructure",
             "common_job_titles": ["Cloud Engineer", "Systems Admin"],
             "key_tools_skills": ["AWS", "Azure", "Terraform", "Bash"]},
            {"name": "Blockchain & Web3",
             "common_job_titles": ["Blockchain Developer", "Smart Contract Engineer"],
             "key_tools_skills": ["Solidity", "Ethereum", "Web3.js"]},
        ],
        "jobs": [
            {
                "title": "Cybersecurity Analyst",
                "description": "Monitor networks, analyze threats, prevent attacks, and harden systems.",
                "key_skills": ["TCP/IP","Firewalls","VPN","Wireshark","Burp Suite","Nmap","Linux CLI","Threat modeling"],
                "learning_resources": [
                    {"name": "TryHackMe", "url": "https://tryhackme.com/"},
                    {"name": "MITRE ATT&CK", "url": "https://attack.mitre.org/"},
                    {"name": "IBM Cybersecurity Analyst Path", "url": "https://www.coursera.org/professional-certificates/ibm-cybersecurity-analyst"},
                ],
                "real_world_projects": ["Phishing analysis","Vuln scan report","Linux log audit"],
            }
        ],
    },
    {
        "name": "Research, Theory & Emerging Tech",
        "focus": "Innovation, theory, and experimental CS work",
        "subfields": [
            {"name": "Computer Vision",
             "common_job_titles": ["CV Engineer", "Research Assistant"],
             "key_tools_skills": ["OpenCV", "TensorFlow", "YOLO"]},
            {"name": "Human-Computer Interaction (HCI)",
             "common_job_titles": ["UX Researcher", "Interaction Designer"],
             "key_tools_skills": ["Figma", "Usability testing", "Research methods"]},
            {"name": "Robotics",
             "common_job_titles": ["Robotics Engineer", "Embedded Systems Dev"],
             "key_tools_skills": ["ROS", "Arduino", "C++", "Python"]},
            {"name": "Quantum Computing",
             "common_job_titles": ["Quantum Researcher", "Quantum SW Dev"],
             "key_tools_skills": ["Qiskit", "IBM Q", "Foundations"]},
            {"name": "Academia/Research",
             "common_job_titles": ["Research Assistant", "Ph.D. Student"],
             "key_tools_skills": ["Publications", "Experimental methods", "LaTeX"]},
        ],
        "jobs": [
            {
                "title": "Quantum Computing Developer",
                "description": "Algorithms/simulations for quantum systems using Qiskit/Cirq/Braket.",
                "key_skills": [
                    "Linear algebra","Quantum mechanics","Python","Qiskit/Cirq/Braket",
                    "Algorithm design","Quantum information"
                ],
                "learning_resources": [
                    {"name": "Qiskit Textbook", "url": "https://qiskit.org/textbook/preface.html"},
                    {"name": "Quantum for the Determined", "url": "https://www.youtube.com/watch?v=JhHMJCUmq28"},
                    {"name": "MITx QC Fundamentals", "url": "https://www.edx.org/professional-certificate/mitx-quantum-computing"},
                ],
                "real_world_projects": [],
            }
        ],
    },
]

class Command(BaseCommand):
    help = "Load career fields, subfields, jobs, skills, and resources"

    def handle(self, *args, **kwargs):
        for f in FIELDS:
            field, _ = Field.objects.update_or_create(name=f["name"], defaults={"focus": f["focus"]})

            # Subfields: create with the FK pointing to field (do NOT use field.subfields.add)
            for sf in f["subfields"]:
                subfield_obj, _ = Subfield.objects.update_or_create(
                    name=sf["name"],
                    defaults={
                        "field": field,
                        "common_job_titles": sf.get("common_job_titles", []),
                        "key_tools_skills": sf.get("key_tools_skills", []),
                    },
                )

            # Jobs are attached to Field (your model); if you want per-Subfield, add an optional FK later
            for j in f.get("jobs", []):
                job, _ = JobExample.objects.update_or_create(
                    field=field,
                    title=j["title"],
                    defaults={"description": j["description"]},
                )

                # Skills (ManyToMany)
                for s in j.get("key_skills", []):
                    skill, _ = Skill.objects.update_or_create(name=s)
                    job.key_skills.add(skill)   # IMPORTANT: use key_skills, not skills

                # Resources
                for r in j.get("learning_resources", []):
                    LearningResource.objects.update_or_create(
                        job_example=job, name=r["name"], url=r["url"]
                    )

                # Projects
                for p in j.get("real_world_projects", []):
                    RealWorldProject.objects.update_or_create(job_example=job, name=p)

        self.stdout.write(self.style.SUCCESS("Career data loaded successfully."))
