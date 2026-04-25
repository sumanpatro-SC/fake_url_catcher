🛡️ Phishing URL Detector 

A real-time phishing URL detection web app built using Python and Flask, designed to help users quickly identify unsafe URLs. Perfect for awareness campaigns, cybersecurity workshops, and hackathons.

💡 Problem Statement

Phishing attacks are a major cybersecurity threat. Users often fall victim to malicious links that steal sensitive information. This tool provides a fast, automated way to detect phishing URLs and educate users about potential risks.

⚡ Features

- ✅ Detects whether a URL uses HTTPS
- ✅ Flags long URLs that may be suspicious
- ✅ Identifies suspicious characters like @ or -
- ✅ Detects URLs using IP addresses instead of domain names
- ✅ Finds common phishing keywords (login, verify, update, etc.)
- ✅ Shows risk score, status, and reasons clearly on the frontend
- ✅ Real-time analysis with instant feedback
- ✅ Beautiful, responsive UI

🏗️ Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  index.html (HTML/CSS/JavaScript)                        │   │
│  │  ┌─────────────────────────────────────────────────────┐ │   │
│  │  │  Input Form: [Enter URL] [Check Button]            │ │   │
│  │  └─────────────────────────────────────────────────────┘ │   │
│  │                      ↓                                    │   │
│  │  script.js - Handles form submission & API calls         │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                            ↓ (POST /check-url)
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK BACKEND                               │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  app.py - Main Flask Application                         │   │
│  │  • Renders index.html                                    │   │
│  │  • Handles POST requests                                │   │
│  │  • Calls analyze_url() from decorator                   │   │
│  └──────────────────────────────────────────────────────────┘   │
│                            ↓                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  decorator.py - URL Analysis Logic                       │   │
│  │  • HTTPS Check                                           │   │
│  │  • URL Length Validation                                 │   │
│  │  • Suspicious Characters Detection                       │   │
│  │  • IP Address Detection                                  │   │
│  │  • Phishing Keywords Search                              │   │
│  │  • Risk Score Calculation (0-10)                         │   │
│  │  • Status Classification (Safe/Suspicious/Phishing)      │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                      ↓ (JSON Response)
                Returns Risk Assessment
```

🔄 Data Flow Diagram

```
User Input (URL)
    ↓
Validate Input (not empty)
    ↓
Pass to analyze_url()
    ├─→ Rule 1: HTTPS Check (Score: +2)
    ├─→ Rule 2: URL Length Check (Score: +2)
    ├─→ Rule 3: Suspicious Characters (Score: +1)
    ├─→ Rule 4: IP Address Detection (Score: +3)
    ├─→ Rule 5: Phishing Keywords (Score: +1)
    ↓
Calculate Total Score
    ↓
Classify Status
    ├─→ Score 0-2: SAFE ✓
    ├─→ Score 3-4: SUSPICIOUS ⚠️
    └─→ Score 5+: PHISHING ✗
    ↓
Return Results
    ├─→ Status
    ├─→ Risk Score
    ├─→ Detailed Reasons
    ↓
Display on Frontend (Real-time)
```

🛠 Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Analysis:** Regex-based URL pattern matching
- **Deployment:** Vercel (with pyproject.toml support)

📁 Project Structure

```
fake_url_catcher/
│
├─ api/
│  └─ app.py                      # Flask backend application
│
├─ decorator.py                   # URL analysis logic & rules
│
├─ templates/
│  └─ index.html                  # Web UI template
│
├─ static/
│  ├─ css/
│  │  └─ style.css                # Responsive styling
│  └─ js/
│     └─ script.js                # Frontend functionality
│
├─ requirements.txt               # Python dependencies
├─ pyproject.toml                 # Project configuration
├─ vercel.json                    # Vercel deployment config
└─ README.md                       # Documentation
```

🚀 Quick Start

**1. Clone the repository:**
```bash
git clone https://github.com/sumanpatro-SC/fake_url_catcher.git
cd fake_url_catcher
```

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Run the application:**
```bash
python api/app.py
```

**4. Open in browser:**
```
http://127.0.0.1:5000/
```

**5. Enter a URL and click "Check" to analyze:**
- The app will instantly analyze the URL
- Display the risk status (Safe/Suspicious/Phishing)
- Show the risk score and detailed reasons

📊 Risk Assessment Rules

| Rule | Points | Condition |
|------|--------|-----------|
| HTTPS Missing | +2 | URL doesn't start with `https://` |
| Long URL | +2 | URL length exceeds 75 characters |
| Suspicious Characters | +1 | Contains `@` or `-` characters |
| IP Address | +3 | Uses IP address instead of domain |
| Phishing Keywords | +1 | Contains: login, verify, update, secure, account, bank |

🎯 Risk Classification

| Score | Status | Indicator |
|-------|--------|-----------|
| 0-2 | ✅ Safe | Green - No suspicious elements detected |
| 3-4 | ⚠️ Suspicious | Orange - Some risky characteristics |
| 5+ | ✗ Phishing | Red - High likelihood of phishing |

📝 Example Analysis

**Safe URL:**
```
Input: https://www.github.com/sumanpatro-SC
Score: 0 → Status: ✅ SAFE
Reasons: None detected
```

**Suspicious URL:**
```
Input: http://site-verify-account.com
Score: 3 → Status: ⚠️ SUSPICIOUS
Reasons:
  • URL does not use HTTPS (+2)
  • Suspicious keyword found: verify (+1)
```

**Phishing URL:**
```
Input: http://192.168.1.1/login?secure=update&account=bank
Score: 7+ → Status: ✗ PHISHING
Reasons:
  • URL does not use HTTPS (+2)
  • IP address used instead of domain (+3)
  • Multiple phishing keywords detected (+1)
```

🔧 How It Works

1. **User enters a URL** in the web interface
2. **JavaScript submits the URL** via POST request to `/check-url`
3. **Flask backend receives the request** and extracts the URL
4. **decorator.py analyzes the URL** against 5 security rules
5. **Risk score is calculated** (0-10 scale)
6. **Status is classified** (Safe/Suspicious/Phishing)
7. **Results are returned as JSON** with details
8. **Frontend displays results** with color-coded indicators and explanations

💡 Use Cases

- 🎓 **Cybersecurity Education** - Teach users about phishing techniques
- 🏢 **Workplace Training** - Security awareness programs
- 🔐 **Email Filter** - Help users identify suspicious links
- 🎯 **Phishing Campaign** - Test employee security awareness
- 🏆 **Hackathon Projects** - Quick prototype for security tools

🚀 Deployment

**Deploy to Vercel:**
```bash
vercel deploy
```

The app is ready for Vercel with:
- ✅ `pyproject.toml` with project metadata
- ✅ `vercel.json` for build configuration
- ✅ Proper dependency management
- ✅ Correct file structure (api/app.py)

🤝 Contributing

Feel free to fork, improve, and submit pull requests!

Possible enhancements:
- Add machine learning models for better detection
- Integrate with URLhaus or PhishTank API
- Add user feedback mechanism
- Support for URL shortener expansion
- Browser extension version

📄 License

This project is open source and available under the MIT License.

🎉 Made with ❤️ for cybersecurity awareness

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