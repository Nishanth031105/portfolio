"""
All of the site's content lives in this file.
Edit the values below and refresh the page — no other file needs to change.

Anything left as an empty string "" or empty list [] is simply hidden on the site,
so you can fill sections in one at a time.
"""

PROFILE = {
    "name": "Nishanth P",
    "initials": "NP",  # shown in the hero if static/img/profile.jpg is missing
    "title": "Aspiring Software Developer",
    "status": "Open to Software Developer internships and roles",  # small badge above the name
    "tagline": "Final-year CSE student who builds real-time AI/ML and web applications with Python, SQL and Flask.",
    "location": "Bengaluru, India",
    "about": (
        "Final-year Computer Science & Engineering student at K S Institute of Technology with hands-on "
        "experience in Python, SQL and Flask. I've built real-time AI/ML and web applications, including a "
        "computer-vision driver drowsiness detection system and a gig-economy marketplace. "
        "I'm looking for a software developer internship or role where I can build impactful software."
    ),
    "email": "nishanthshetty620@gmail.com",
    "phone": "+91 74117 48091",
    "github": "https://github.com/Nishanth031105",
    "linkedin": "https://www.linkedin.com/in/nishanthp-shetty/",
    "resume_pdf": "resume.pdf",
}

EDUCATION = [
    {
        "degree": "B.E. in Computer Science & Engineering",
        "school": "K S Institute of Technology, Bengaluru",
        "years": "2023 – 2027",
        "detail": "CGPA: 7.71 / 10",
    },
    {
        "degree": "Class XII",
        "school": "",
        "years": "",
        "detail": "89.4%",
    },
]

PUBLICATION = {
    "title": "WakeNet: Real-Time Driver Drowsiness Detection Using YOLOv8 and Vision Transformers",
    "journal": "IJARBEST, Vol. 12, Issue 9, September 2026, pp. 40–47",
    "conference": "Presented at the 17th International Conference on Recent Engineering and Technology (ICRET 2026)",
    "authors": "Dr. Sunita Chalageri, Priyadharshini E P, Namratha M H, Nishanth P, Nikhil Kumar P E",
    "url": "https://ijarbest.com/journal/V12i9",
    "summary": (
        "Co-authored research combining YOLOv8 face-region detection with Vision Transformers "
        "and CLAHE low-light enhancement to catch micro-blinks and yawns in real time."
    ),
    # Side panel: model pipeline (last step is highlighted) and headline results
    "pipeline": ["Camera", "CLAHE", "YOLOv8", "ViT", "Alert"],
    "metrics": [
        {"value": "97.2%", "label": "Accuracy, normal lighting"},
        {"value": "92.8%", "label": "Accuracy, low light"},
        {"value": "~30 ms", "label": "Average inference per frame"},
        {"value": "~33 FPS", "label": "Effective frame rate"},
    ],
    "evaluated_on": "Evaluated on the UTA-RLDD and DDD benchmark datasets",
}

PROJECTS = [
    {
        "name": "NoNap",
        "kicker": "Team project · Road safety",
        "summary": "Real-time driver drowsiness detection app built on the WakeNet research.",
        "highlights": [
            "Analyses live camera feeds with computer vision and Vision Transformers to detect signs of drowsiness.",
            "Detects fatigue early and alerts the driver to help reduce accidents caused by drowsy driving.",
        ],
        "stack": ["Python", "YOLOv8", "ViT", "FastAPI"],
        "links": [{"label": "View on GitHub", "url": "https://github.com/priyadharshiniep05/NoNap"}],
    },
    {
        "name": "Gig Platform",
        "kicker": "Web platform",
        "summary": "A real-time platform for finding and posting gig-based work.",
        "highlights": [
            "Connects workers with clients for short-term jobs through real-time job posting and application management.",
            "Designed the MySQL database schema and wrote the SQL queries for users, jobs, applications and platform data.",
        ],
        "stack": ["Python", "SQL", "MySQL"],
        "links": [{"label": "View on GitHub", "url": "https://github.com/Nishanth031105/gig-platform"}],
    },
    {
        "name": "Traffic Congestion Prediction",
        "kicker": "Data · Python",
        "summary": "Predicts traffic congestion using histogram analysis and real-time data.",
        "highlights": [
            "Processes historical and real-time traffic data to analyse traffic patterns and estimate congestion levels.",
            "Applies data-processing and prediction techniques to flag congestion-prone routes and support better route planning.",
        ],
        "stack": ["Python", "Real-time data processing"],
        "links": [{"label": "View on GitHub", "url": "https://github.com/Nishanth031105/traffic-conjestion"}],
    },
    {
        "name": "AquaAlert",
        "kicker": "Disaster resilience · ML",
        "summary": "A hyperlocal flood-prediction and community alert system that reaches people even with weak internet.",
        "highlights": [
            "Random Forest model turns live rainfall and river-level data into a flood-risk score.",
            "SMS alerts via Twilio, plus an offline-ready app with live flood-zone maps.",
        ],
        "stack": ["Python", "Flask", "scikit-learn", "Twilio", "PWA"],
        "links": [{"label": "View on GitHub", "url": "https://github.com/Nishanth031105/AquaAlert"}],
    },
]

# Achievements timeline (left). "kicker" is the small label above each title.
ACHIEVEMENTS = [
    {
        "kicker": "Research · 2026",
        "title": "WakeNet published in IJARBEST",
        "detail": "Vol. 12, Issue 9 (September 2026). Co-authored with Dr. Sunita Chalageri and team.",
    },
    {
        "kicker": "Conference · 2026",
        "title": "Presented at ICRET 2026",
        "detail": "17th International Conference on Recent Engineering and Technology, Sai Vidya Institute of Technology, Bengaluru.",
    },
    {
        "kicker": "Volunteering · 2026",
        "title": "Volunteer, Sentinel Hack 6.0",
        "detail": "24-hour state-level hackathon run by the CSE department, K S Institute of Technology.",
    },
    {
        "kicker": "Hackathons",
        "title": "Participant in 5 hackathons",
        "detail": "Hackzion v2, Hackzion v3 (national level, AIML), Axiom (state level), Nullpoint and Innovathon.",
    },
    {
        "kicker": "Certification · 2026",
        "title": "NPTEL: Introduction to Machine Learning",
        "detail": "12-week course by IIT Madras, Jan–Apr 2026.",
    },
]

# Courses & Training card (right)
COURSES = [
    "Introduction to Machine Learning: NPTEL, IIT Madras",
    "3-Day Workshop on Generative AI: K S Institute of Technology & Computer Society of India",
]

# Certificates: just drop .jpg / .png / .webp images into static/certificates/.
# The file name becomes the caption ("aws-cloud-practitioner.png" -> "Aws Cloud Practitioner").
