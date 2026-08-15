import pandas as pd
import os


profiles = [

    {
        "career": "Data Analyst",
        "description": "Analyzes business data to discover trends, create reports, and support better decisions.",
        "difficulty": "Beginner to Intermediate",
        "tools": "Python, SQL, Excel, Power BI, Tableau",
        "job_tasks": "Clean data, analyze datasets, create dashboards, generate reports, identify trends.",
        "recommended_projects": "Sales Dashboard, Customer Churn Analysis, E-commerce Data Analysis",
        "learning_path": "Excel → SQL → Statistics → Power BI → Python → Data Analysis"
    },

    {
        "career": "Data Scientist",
        "description": "Uses statistics, programming, and machine learning to extract insights and build predictive models.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Python, SQL, Pandas, Scikit-learn, TensorFlow, PyTorch",
        "job_tasks": "Analyze data, build ML models, perform statistical analysis, engineer features, communicate insights.",
        "recommended_projects": "House Price Prediction, Customer Churn Prediction, Fraud Detection",
        "learning_path": "Python → Statistics → SQL → Pandas → Machine Learning → Deep Learning"
    },

    {
        "career": "Data Engineer",
        "description": "Builds and maintains systems that collect, process, transform, and store large amounts of data.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Python, SQL, Docker, Cloud, Linux, Git",
        "job_tasks": "Build data pipelines, manage databases, process large datasets, maintain data infrastructure.",
        "recommended_projects": "ETL Pipeline, Data Warehouse, Real-time Data Pipeline",
        "learning_path": "Python → SQL → Databases → Linux → Cloud → Data Pipelines → Docker"
    },

    {
        "career": "Machine Learning Engineer",
        "description": "Develops and deploys machine learning systems that can make predictions from data.",
        "difficulty": "Advanced",
        "tools": "Python, Scikit-learn, TensorFlow, PyTorch, Docker, Cloud",
        "job_tasks": "Train models, optimize ML systems, deploy models, monitor model performance.",
        "recommended_projects": "Recommendation System, Fraud Detection Model, Image Classifier",
        "learning_path": "Python → Statistics → Machine Learning → Deep Learning → APIs → Docker → Cloud"
    },

    {
        "career": "AI Engineer",
        "description": "Builds intelligent applications using machine learning, deep learning, generative AI, and AI APIs.",
        "difficulty": "Advanced",
        "tools": "Python, PyTorch, TensorFlow, APIs, Docker, Cloud",
        "job_tasks": "Build AI applications, integrate AI models, develop intelligent features, deploy AI systems.",
        "recommended_projects": "AI Chatbot, Document Analyzer, AI Recommendation System",
        "learning_path": "Python → ML → Deep Learning → NLP → Generative AI → APIs → Cloud"
    },

    {
        "career": "MLOps Engineer",
        "description": "Combines machine learning with DevOps practices to deploy and maintain reliable ML systems.",
        "difficulty": "Advanced",
        "tools": "Python, Docker, Kubernetes, Git, Linux, Cloud",
        "job_tasks": "Deploy ML models, build CI/CD pipelines, monitor models, manage ML infrastructure.",
        "recommended_projects": "ML Deployment Pipeline, Model Monitoring System, Automated Training Pipeline",
        "learning_path": "Python → ML → Linux → Git → Docker → Kubernetes → Cloud → MLOps"
    },

    {
        "career": "NLP Engineer",
        "description": "Develops systems that allow computers to understand and process human language.",
        "difficulty": "Advanced",
        "tools": "Python, PyTorch, TensorFlow, NLP libraries, APIs",
        "job_tasks": "Process text, train language models, build chatbots, classify and analyze text.",
        "recommended_projects": "Sentiment Analysis, Chatbot, Text Classification System",
        "learning_path": "Python → ML → NLP → Deep Learning → Transformers → LLMs → APIs"
    },

    {
        "career": "Computer Vision Engineer",
        "description": "Builds AI systems that understand images and video using computer vision and deep learning.",
        "difficulty": "Advanced",
        "tools": "Python, OpenCV, PyTorch, TensorFlow, Docker",
        "job_tasks": "Process images, train vision models, object detection, image classification.",
        "recommended_projects": "Face Detection, Object Detection, Image Classification",
        "learning_path": "Python → OpenCV → ML → CNNs → Object Detection → Deep Learning"
    },

    {
        "career": "Research Scientist",
        "description": "Conducts research to develop new algorithms, models, and techniques in artificial intelligence and computing.",
        "difficulty": "Advanced",
        "tools": "Python, PyTorch, TensorFlow, Linux, Git",
        "job_tasks": "Conduct experiments, develop algorithms, analyze results, publish research.",
        "recommended_projects": "ML Research Experiment, Neural Network Study, Optimization Research",
        "learning_path": "Python → Mathematics → Statistics → ML → Deep Learning → Research Methods"
    },

    {
        "career": "Software Engineer",
        "description": "Designs, develops, tests, and maintains software applications and systems.",
        "difficulty": "Intermediate",
        "tools": "Java, C++, Python, Git, Linux, APIs",
        "job_tasks": "Write software, design systems, debug applications, write tests, maintain code.",
        "recommended_projects": "Banking System, Inventory System, REST API",
        "learning_path": "Programming → OOP → Data Structures → Algorithms → Git → Software Engineering"
    },

    {
        "career": "Backend Developer",
        "description": "Develops the server-side logic, databases, and APIs that power web and mobile applications.",
        "difficulty": "Intermediate",
        "tools": "Python, Java, SQL, APIs, Docker, Git",
        "job_tasks": "Build APIs, design databases, implement business logic, maintain backend systems.",
        "recommended_projects": "REST API, Authentication System, E-commerce Backend",
        "learning_path": "Python/Java → SQL → APIs → Backend Framework → Authentication → Docker"
    },

    {
        "career": "Frontend Developer",
        "description": "Creates the user-facing parts of websites and web applications.",
        "difficulty": "Beginner to Intermediate",
        "tools": "HTML, CSS, JavaScript, Git, Figma",
        "job_tasks": "Build interfaces, implement responsive designs, interact with APIs, optimize user experience.",
        "recommended_projects": "Portfolio Website, E-commerce Website, Dashboard UI",
        "learning_path": "HTML → CSS → JavaScript → Git → React → APIs"
    },

    {
        "career": "Full Stack Developer",
        "description": "Works on both the frontend and backend components of web applications.",
        "difficulty": "Intermediate",
        "tools": "JavaScript, HTML, CSS, Python, SQL, APIs, Git",
        "job_tasks": "Build complete web applications, create APIs, manage databases, develop interfaces.",
        "recommended_projects": "E-commerce Platform, Social Media App, Learning Management System",
        "learning_path": "HTML/CSS → JavaScript → Frontend Framework → Backend → SQL → APIs"
    },

    {
        "career": "Mobile App Developer",
        "description": "Designs and develops applications for smartphones and tablets.",
        "difficulty": "Intermediate",
        "tools": "Java, JavaScript, Git, APIs, Figma",
        "job_tasks": "Develop mobile applications, integrate APIs, implement UI, test applications.",
        "recommended_projects": "Expense Tracker, Fitness App, Food Delivery App",
        "learning_path": "Programming → Mobile Framework → UI Design → APIs → Databases → Deployment"
    },

    {
        "career": "Cloud Engineer",
        "description": "Designs, deploys, and manages applications and infrastructure in cloud environments.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Cloud Platforms, Linux, Docker, Kubernetes, Networking, Git",
        "job_tasks": "Deploy cloud infrastructure, manage services, monitor systems, automate deployments.",
        "recommended_projects": "Cloud Web Deployment, Cloud Storage System, Scalable Web Application",
        "learning_path": "Linux → Networking → Cloud Fundamentals → Docker → Kubernetes → Cloud Architecture"
    },

    {
        "career": "DevOps Engineer",
        "description": "Automates software development and deployment processes while improving infrastructure reliability.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Linux, Git, Docker, Kubernetes, Cloud, CI/CD",
        "job_tasks": "Build CI/CD pipelines, automate deployments, manage infrastructure, monitor applications.",
        "recommended_projects": "CI/CD Pipeline, Dockerized Application, Kubernetes Deployment",
        "learning_path": "Linux → Git → Bash → Docker → CI/CD → Kubernetes → Cloud"
    },

    {
        "career": "Solutions Architect",
        "description": "Designs high-level technical solutions that meet business and engineering requirements.",
        "difficulty": "Advanced",
        "tools": "Cloud, Networking, APIs, Linux, Docker",
        "job_tasks": "Design systems, select technologies, create architecture plans, communicate technical solutions.",
        "recommended_projects": "Cloud Architecture Design, Microservices Architecture, Scalable E-commerce Architecture",
        "learning_path": "Software Engineering → Networking → Cloud → Distributed Systems → Architecture"
    },

    {
        "career": "Network Engineer",
        "description": "Designs, configures, maintains, and troubleshoots computer networks.",
        "difficulty": "Intermediate",
        "tools": "Linux, Networking, Cloud, Cybersecurity",
        "job_tasks": "Configure networks, troubleshoot connectivity, manage network devices, monitor network performance.",
        "recommended_projects": "Network Simulation, Office Network Design, Network Monitoring System",
        "learning_path": "Networking Fundamentals → TCP/IP → Routing → Switching → Linux → Network Security"
    },

    {
        "career": "Cybersecurity Analyst",
        "description": "Protects organizations by monitoring systems, identifying threats, and responding to security incidents.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Linux, Networking, Python, Cybersecurity, Cloud",
        "job_tasks": "Monitor security events, investigate incidents, identify vulnerabilities, analyze threats.",
        "recommended_projects": "Security Log Analyzer, Vulnerability Scanner, Network Monitoring Tool",
        "learning_path": "Networking → Linux → Security Fundamentals → Python → Ethical Hacking → SOC"
    },

    {
        "career": "Database Administrator",
        "description": "Manages databases to ensure performance, availability, security, and reliability.",
        "difficulty": "Intermediate",
        "tools": "SQL, Linux, Cloud, Python",
        "job_tasks": "Manage databases, optimize queries, perform backups, manage users and security.",
        "recommended_projects": "Database Management System, Backup System, SQL Performance Analyzer",
        "learning_path": "SQL → Database Design → Linux → Database Administration → Cloud Databases"
    },

    {
        "career": "Business Analyst",
        "description": "Connects business needs with technical solutions by analyzing processes, requirements, and data.",
        "difficulty": "Beginner to Intermediate",
        "tools": "Excel, SQL, Power BI, Tableau, Project Management",
        "job_tasks": "Gather requirements, analyze processes, create reports, communicate with stakeholders.",
        "recommended_projects": "Business Dashboard, Process Improvement Analysis, Sales Analysis",
        "learning_path": "Excel → Business Analysis → SQL → Power BI → Requirements Engineering"
    },

    {
        "career": "Product Manager",
        "description": "Leads the development of products by understanding users, business goals, and technical possibilities.",
        "difficulty": "Intermediate to Advanced",
        "tools": "Figma, Project Management, Analytics, Communication",
        "job_tasks": "Define product requirements, prioritize features, analyze users, coordinate development teams.",
        "recommended_projects": "Product Case Study, Mobile App Product Plan, SaaS Product Roadmap",
        "learning_path": "Business → Product Management → UX → Analytics → Agile → Product Strategy"
    },

    {
        "career": "QA / Test Engineer",
        "description": "Ensures software quality by identifying defects and verifying that applications meet requirements.",
        "difficulty": "Beginner to Intermediate",
        "tools": "Python, Java, Git, APIs, SQL",
        "job_tasks": "Create test cases, automate tests, report bugs, perform API and regression testing.",
        "recommended_projects": "Automated Testing Framework, API Testing Project, Web Application Test Suite",
        "learning_path": "Testing Fundamentals → Test Cases → SQL → APIs → Automation → CI/CD"
    },

    {
        "career": "UI/UX Designer",
        "description": "Designs intuitive and visually appealing digital experiences based on user needs and behavior.",
        "difficulty": "Beginner to Intermediate",
        "tools": "Figma, UI/UX, HTML/CSS, Communication",
        "job_tasks": "Conduct user research, create wireframes, design interfaces, prototype applications.",
        "recommended_projects": "Mobile App Redesign, E-commerce UI, Dashboard Design",
        "learning_path": "Design Fundamentals → UX Research → Wireframes → Figma → Prototyping → Design Systems"
    }
]


# ============================================================
# CREATE DATAFRAME
# ============================================================

df = pd.DataFrame(
    profiles
)


# ============================================================
# VALIDATION
# ============================================================

print("=" * 60)
print("CAREER PROFILE GENERATOR")
print("=" * 60)

print(
    f"Number of careers: {len(df)}"
)

print("\nCareers:")

for career in df["career"]:
    print(
        f" - {career}"
    )


# ============================================================
# SAVE
# ============================================================

os.makedirs(
    "data",
    exist_ok=True
)

output_path = "data/career_profiles.csv"

df.to_csv(
    output_path,
    index=False
)


print("\n" + "=" * 60)
print("CAREER PROFILES CREATED")
print("=" * 60)

print(
    f"Saved to: {output_path}"
)

print("=" * 60)