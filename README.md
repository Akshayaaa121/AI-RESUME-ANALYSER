AI Resume Analyzer

This project is an AI-powered web application that helps analyze resumes and provide meaningful feedback. The goal of this project is to simulate how modern Applicant Tracking Systems (ATS) evaluate resumes and to give users clear suggestions on how to improve their chances of getting shortlisted.

The application allows users to upload their resume in PDF or DOCX format and receive structured feedback generated using a language model. It also calculates an ATS score based on important factors such as keywords, resume length, and presence of key sections.

In addition to basic analysis, the project includes features like skill gap detection and resume matching with a job description. This helps users understand what skills they are missing and how well their resume aligns with a specific role. A semantic similarity score is also calculated using natural language processing techniques to provide a deeper comparison between the resume and job description.

The application is built using Streamlit for the frontend, making it simple and interactive. The backend uses Python along with the Gemini API for generating intelligent feedback. Scikit-learn is used for implementing TF-IDF based similarity, and pandas is used for handling data and visualizations.

To run the project locally, install the required dependencies and start the Streamlit server. You will also need to create an environment file and add your API key.

Steps to run the project

Install dependencies using pip install -r requirements.txt
Run the application using streamlit run app.py

Before running, create a file named .env and add your API key in the following format

GEMINI_API_KEY=your_api_key_here

This project was built as part of learning and exploring machine learning, natural language processing, and building real-world applications. It can be further improved by adding features like resume keyword highlighting, PDF report generation, and deployment for public use.
<img width="1892" height="882" alt="Screenshot 2026-04-01 145735" src="https://github.com/user-attachments/assets/d4e7751c-1eaf-44e6-85b6-34c3c443da86" />
<img width="1909" height="888" alt="Screenshot 2026-04-01 145749" src="https://github.com/user-attachments/assets/c8e4f65e-4cd4-4e66-aa6d-3f436a7ec82b" />
<img width="1888" height="877" alt="Screenshot 2026-04-01 145803" src="https://github.com/user-attachments/assets/8ee1ec52-1321-48af-a073-ab685f368382" />
<img width="1840" height="900" alt="Screenshot 2026-04-01 145818" src="https://github.com/user-attachments/assets/a53d4cc1-c79d-43f3-bf6f-dd8d909b0627" />
<img width="1910" height="861" alt="Screenshot 2026-04-01 145832" src="https://github.com/user-attachments/assets/1ab53fe7-8419-4276-9cd9-e59f1f571242" />
![Uploading Screenshot 2026-04-01 145849.png…]()
