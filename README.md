# 🚀 Resume Screening System

An AI-powered Resume Screening and Applicant Ranking System built using Python and Streamlit. This project automates the recruitment process by analyzing resumes against a given job description and ranking candidates based on matching scores.

---

# 📌 Features

✅ Upload multiple resumes (PDF, DOCX, TXT)  
✅ Paste job description dynamically  
✅ AI-based resume screening  
✅ Resume ranking and scoring  
✅ Shortlisted and rejected candidate classification  
✅ KPI dashboard with real-time updates  
✅ Download screening results as CSV  
✅ Modern professional dark-themed UI  
✅ Interactive Streamlit dashboard  

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- PDFPlumber
- python-docx
- NumPy

---

# 📂 Project Structure

```text
Automated-Resume-Screening-Tool/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── resumes/
│   ├── Amit_resume.txt
│   ├── Anjali_resume.txt
│   ├── Kiran_resume.txt
│   ├── Priya_resume.txt
│   ├── Rahul_resume.txt
│   └── Sneha_resume.txt
│
├── outputs/
│   ├── dashboard.png
│   ├── dashboard1.png
│   ├── csv.png
│   └── results.csv
│
└── src/
```

---

# 🖥️ Dashboard Preview

## Main Dashboard

![Dashboard](outputs/dashboard.png)

## Screening Results

![Results](outputs/dashboard1.png)

## CSV Output

![CSV](outputs/csv.png)



## 🎥 Project Demo

Click below to watch the demo video of the Automated Resume Screening System:
[▶ Watch Demo Video](https://raw.githubusercontent.com/Swetha07062003/Automated-Resume-Screening-Tool/main/outputs/Resume_Screening_System.mp4)

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Automated-Resume-Screening-Tool.git
```

Move into the project folder:

```bash
cd Automated-Resume-Screening-Tool
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

# 📊 How It Works

1. Upload resumes in PDF/DOCX/TXT format  
2. Paste the job description  
3. Click on “Start Resume Screening”  
4. The system:
   - Extracts resume text
   - Compares resumes with the job description
   - Calculates similarity scores
   - Shortlists the best candidates
5. Download final screening results as CSV  

---

# 📈 Output

The system generates:

- Resume scores
- Shortlisted candidates
- Rejected candidates
- KPI metrics
- CSV downloadable report

---

# 🔥 Future Enhancements

- NLP-based semantic matching
- AI chatbot for recruiters
- Resume keyword suggestions
- ATS compatibility checker
- Database integration
- Authentication system
- Email notification support

---

# 👩‍💻 Author

Swetha K


---
