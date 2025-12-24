🛡️ Phishing URL Detector 

A real-time phishing URL detection web app built using Python and Flask, designed to help users quickly identify unsafe URLs. Perfect for awareness campaigns, cybersecurity workshops, and hackathons.

💡 Problem Statement

Phishing attacks are a major cybersecurity threat. Users often fall victim to malicious links that steal sensitive information. This tool provides a fast, automated way to detect phishing URLs and educate users about potential risks.

⚡ Features

Detects whether a URL uses HTTPS.

Flags long URLs that may be suspicious.

Identifies suspicious characters like @ or -.

Detects URLs using IP addresses instead of domain names.

Finds common phishing keywords (login, verify, update, etc.).

Shows risk score, status, and reasons clearly on the frontend.

🛠 Tech Stack

Backend: Python, Flask

Frontend: HTML, CSS, JavaScript

Logic: Regex-based URL analysis

📁 Project Structure
phishing-url-detector/
│
├─ app.py                 # Flask backend
├─ decorator.py           # URL analysis logic
├─ templates/
│  └─ index.html          # Webpage UI
├─ static/
│  ├─ css/
│  │  └─ style.css        # Styling
│  └─ js/
│     └─ script.js        # Frontend JS logic
└─ README.md

🚀 How to Run

Clone the repo:

git clone <repository_url>
cd phishing-url-detector


Install Flask:

pip install flask


Run the app:

python app.py


Open in browser:

http://127.0.0.1:5000/


Enter a URL and click Check to see the risk assessment.

🎯 How it Works

The app sends the input URL to the backend.

The URL is analyzed for:

HTTPS usage

URL length

Suspicious characters

IP addresses in URL

Common phishing keywords

Each triggered rule adds to a risk score.

Status is classified as:

Score	Status
0-2	Safe
3-4	Suspicious
5+	Phishing

Results are displayed on the webpage in real-time.

🔍 Example

Input URL:

http://123.45.67.89/login


Output:

Status: Phishing

Risk Score: 6

Reasons:

URL does not use HTTPS

IP address used instead of domain

Suspicious keyword found: login

🏆 Why This Project for Hackathon?

Real-time, interactive phishing detection.

Easy to deploy and demo in hackathon environments.

Educates users about cybersecurity threats.

Minimalistic design, user-friendly UI, and clear results.

📌 Future Improvements

Add machine learning-based phishing detection.

Integrate browser extension for live URL scanning.

Maintain a database of known phishing URLs for faster results.