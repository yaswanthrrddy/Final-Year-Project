# 🛡️ SecureAI - Deep Learning Security Analysis System

AI-powered security advisor for machine learning and deep learning models with image spam detection.

## ✨ Features

- 🎯 **Security Threat Analysis** - Identify vulnerabilities in ML/DL models
- 🛡️ **Defense Recommendations** - Get actionable security measures
- 🖼️ **Image Spam Detection** - Upload images to detect spam/ads
- 📊 **Dataset Security Checker** - Detect data poisoning and vulnerabilities
- 💾 **User Authentication** - Secure signup/login with database
- 🌙 **Modern Dark UI** - Professional sidebar interface
- 📊 **Chat History** - All conversations saved to database

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Application
```bash
python app.py
```

### 3. Open Browser
```
http://localhost:5000
```
You'll see the landing page with project overview.

### 4. Create Account
- Click "Sign up"
- Enter username, email, password
- Login and start chatting!

## 💡 Usage Examples

### Text Analysis
```
"How can I protect my image classifier from adversarial attacks?"
```
Get detailed threat analysis and defense mechanisms.

### Image Spam Detection
1. Click "📎 Upload Image"
2. Select any image
3. Get spam risk analysis with recommendations

### Dataset Security Check
1. Click "📊 Check Dataset" button
2. Enter dataset information:
   - Total samples
   - Number of classes  
   - Feature dimensions
   - Dataset type
3. Get comprehensive security analysis:
   - Data poisoning risk assessment
   - Class imbalance detection
   - Vulnerability identification
   - Defense recommendations based on research

## 🗄️ Database

- **SQLite** database (`security_app.db`)
- **Users table** - Secure password hashing
- **Chat history** - All conversations saved

## 🎯 Security Coverage

### Attack Types (6)
- Adversarial Attacks (FGSM, DeepFool)
- Data Poisoning (Label Flipping)
- Model Inversion (Privacy Leakage)
- Backdoor Attacks (Trojan Models)
- Model Extraction (Model Stealing)
- Physical-World Attacks (Adversarial Patches)

### Defense Mechanisms (16+)
- Adversarial Training
- Defensive Distillation
- Differential Privacy
- Input Validation & Sanitization
- Data Validation & Anomaly Detection
- Model Inspection
- Rate Limiting
- And more...

### Research-Based
Based on "Security Issues and Defensive Approaches in Deep Learning Frameworks"  
Tsinghua Science and Technology, 2021

## 📁 Project Structure

```
Security_app/
├── app.py                  # Flask backend
├── analysis_engine.py      # Security analysis logic
├── database.py             # SQLite database handler
├── spam_detector.py        # Image spam detection
├── dataset_checker.py      # Dataset security checker (NEW)
├── knowledge_base.json     # Attack/defense database
├── requirements.txt        # Dependencies
├── templates/
│   ├── index.html         # Chat interface
│   ├── login.html         # Login page
│   └── signup.html        # Signup page
└── static/
    ├── style.css          # Dark theme UI
    └── script.js          # Frontend logic
```

## 🔒 Security Features

- ✅ Werkzeug password hashing
- ✅ Session-based authentication
- ✅ Input validation
- ✅ SQL injection protection
- ✅ Secure file handling

## 🎓 Use Cases

- **Students** - Learn ML security concepts
- **Developers** - Quick security assessments
- **Researchers** - Attack-defense reference
- **Companies** - Initial threat analysis

## 📊 Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Security:** Werkzeug
- **Image Processing:** Pillow

## ⚠️ Note

This is an educational tool for security analysis and learning. It does not perform actual attacks or guarantee 100% security.

## 📝 License

Educational use only.

---

**Built with ❤️ for ML Security Education**
