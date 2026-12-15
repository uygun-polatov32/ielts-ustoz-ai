#IELTS Ustoz AI-AutomatedIELTS Handout Generator

**IELTS Ustoz AI** is in AI-powered web application built for IELTS instructors and learners to generate ready-to-print '.docx' lesson handouts ins econds.By entering a topic,exam section,and target band score,teachers receive structured reading pessages,vocabulary lists,and exam-style questions formatted into a downloadable Microsoft Word document.

**Live Demo:**[https://onrender.com](https://onrender.com)


---


## Key Features

-**AI-Driven Content Generation:**Uses Google`s Gemini API('google-genai'SDK)to create tailored IELTS materials based on specific topics and target band scores(e.g., Band 6.0-6.5, 7.0+).
-**Section-Specific Templates:**Supports generating structured exercises for different IELTS modules (such as Reading passages with True/False/Not Given questions).
-**Instant.'.docx' Export:**Automatically formats generated content into clean,downloadable Word documents using 'python-docx' for immediate classroom use.
-**Responsive Web Interface:**Lightweight and user-friendly interface built with FastApi,HTML5, and CSS3.


---


## Tech Stack

**Backend:**Python,FastApi,Uvicorn
**AI Integration:**Google Genai SDK ('gemini-2.5-flash-lite')
**Document Processing:**'python-docx'
**Frontend:**HTML5,CSS3,Jinja2
**Deployment:**Render


## Local Setup & Installation

To run this project locally on your machine:


1.**Clone the respiratory:**
'''bash
git clone https://github.com
cd ielts-ustoz ai


2.**Create and activate a virtual environment:**
'''bash
python -m venv venv
#  On Windows:
venv/Scripts/activate
#  On macOS /Linux:
source venv/bin/activate
'''


3.**Install dependencies:**
'''bash
pip install -r requirements.txt
'''



4.**Configure environment variables:**
Create a '.env' file in the root directory and add your Google AI Studio API key:
'''env
GEMINI_API_KEY=your_gemini_api_key_here
'''



5.**Run the application:**
'''bash
uvicorn main:app --reload



Open your browser and navigate to 'http://127.0.0.1:8000'.


---



## Project Structure

-'services/ielts-generator.py'-Gemini API intergartion&.docx file builder
-'static/style.css' -Application styling
-'templates/index.html/- Main web interface
-'main.py' - FastApi routes & request handling 
-'requirements.txt'- Python dependencies
-'README.md - Project documentation
























































