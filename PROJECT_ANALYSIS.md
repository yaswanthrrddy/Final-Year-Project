# 🔒 ShieldML - Complete Project Analysis & System Architecture

## 📋 PROJECT OVERVIEW

**Name:** ShieldML - Deep Learning Security Analysis System  
**Type:** Web-based AI Security Advisor  
**Purpose:** Analyze security vulnerabilities in ML/DL models, detect image spam/adversarial attacks, and identify dataset poisoning  
**Tech Stack:** Python Flask, SQLite, TensorFlow, Scikit-learn, HTML/CSS/JavaScript  

---

## 🏗️ SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│  (HTML/CSS/JS - Landing Page, Login, Signup, Chat Dashboard)   │
└────────────────────┬────────────────────────────────────────────┘
                     │ HTTP Requests (REST API)
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK APPLICATION                          │
│                         (app.py)                                │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Routes: /login, /signup, /dashboard, /api/chat, etc.   │  │
│  │  Session Management, Authentication, File Upload        │  │
│  └──────────────────────────────────────────────────────────┘  │
└───┬─────────────┬──────────────┬──────────────┬────────────────┘
    │             │              │              │
    ▼             ▼              ▼              ▼
┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│Database │  │Analysis  │  │Image     │  │Dataset       │
│Module   │  │Engine    │  │Security  │  │Risk Analyzer │
│         │  │          │  │Analyzer  │  │              │
└─────────┘  └──────────┘  └──────────┘  └──────────────┘
    │             │              │              │
    ▼             ▼              ▼              ▼
┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│SQLite   │  │Knowledge │  │MobileNet │  │Isolation     │
│security │  │Base JSON │  │V2 CNN    │  │Forest ML     │
│_app.db  │  │10 Attacks│  │TensorFlow│  │Scikit-learn  │
└─────────┘  └──────────┘  └──────────┘  └──────────────┘
```

---

## 📂 PROJECT STRUCTURE

```
Security_app/
│
├── app.py                          # Main Flask application (entry point)
│
├── backend/                        # All Python modules
│   ├── __init__.py                # Package initializer
│   ├── analysis_engine.py         # NLP-based threat detection engine
│   ├── database.py                # SQLite database handler
│   ├── image_security_analyzer.py # Deep learning image analysis
│   ├── ml_risk_analyzer.py        # ML-based dataset risk detection
│   ├── dataset_analyzer.py        # Chart generation & reporting
│   ├── spam_detector_ml.py        # Image spam detection
│   └── knowledge_base.json        # Attack/defense database
│
├── templates/                      # HTML templates
│   ├── landing.html               # Landing page
│   ├── login.html                 # Login page
│   ├── signup.html                # Signup page
│   └── index.html                 # Chat dashboard
│
├── static/                         # Frontend assets
│   ├── style.css                  # Dashboard dark theme
│   ├── landing.css                # Landing page styles
│   └── script.js                  # Frontend logic
│
├── test_datasets/                  # 20 CSV test files
├── test_images/                    # 7 test images
├── security_app.db                # SQLite database
├── requirements.txt               # Python dependencies
└── README.md                      # Documentation
```

---

## 🔧 CORE MODULES EXPLAINED

### 1️⃣ **app.py** - Flask Application (Main Entry Point)

**Purpose:** HTTP server, routing, session management, API endpoints

**Key Routes:**
- `GET /` → Landing page
- `GET /login` → Login page
- `POST /login` → Authenticate user
- `GET /signup` → Signup page
- `POST /signup` → Create new user
- `GET /dashboard` → Chat interface (requires login)
- `POST /api/chat` → Process text/image analysis
- `POST /api/analyze-dataset` → Upload CSV for ML analysis
- `GET /api/download-report` → Download HTML report
- `GET /api/threat-history` → Get user's threat history

**Flow:**
1. User logs in → Session created
2. User sends message → `/api/chat` endpoint
3. Route to appropriate analyzer (text/image/dataset)
4. Save results to database
5. Return JSON response to frontend

---

### 2️⃣ **backend/analysis_engine.py** - Security Analysis Engine

**Purpose:** NLP-based threat detection from user queries

**Key Methods:**
- `analyze_intent(query)` → Extract model type, domain, threats
- `_detect_model_type()` → Identify CNN, RNN, Transformer, GAN, RL
- `_detect_domain()` → Identify computer vision, NLP, healthcare, finance, IoT
- `_detect_threats()` → Match keywords to 10 attack types
- `_calculate_confidence()` → Score 50-95% based on keyword matches
- `classify_threats()` → Get detailed threat information
- `recommend_defenses()` → Map threats to 25 defense mechanisms
- `generate_response()` → Create clean formatted response

**Attack Types Detected (10):**
1. Adversarial Attacks (FGSM, PGD, DeepFool)
2. Data Poisoning (Label Flipping)
3. Model Inversion (Privacy Leakage)
4. Backdoor Attacks (Trojan Models)
5. Model Extraction (Model Stealing)
6. Physical-World Attacks (Adversarial Patches)
7. Gradient Masking
8. Evasion Attacks
9. Byzantine Attacks
10. Sybil Attacks

**Defense Mechanisms (25):**
- Adversarial Training, Defensive Distillation, Input Validation
- Differential Privacy, Data Validation, Model Inspection
- Rate Limiting, Ensemble Methods, Gradient Regularization
- And 16 more...

**Example Flow:**
```
User: "How to protect my CNN from adversarial attacks?"
↓
analyze_intent() → model_type="cnn", threats=["adversarial_attacks"]
↓
classify_threats() → Get attack details
↓
recommend_defenses() → Return top 5 defenses
↓
generate_response() → Format clean text with emojis
```

---

### 3️⃣ **backend/image_security_analyzer.py** - Deep Learning Image Analysis

**Purpose:** Detect adversarial perturbations, spam, and malicious content in images

**Architecture:**
```
Image Upload (Base64)
    ↓
Decode & Load (PIL)
    ↓
┌─────────────────────────────────────────────┐
│  3-Part Analysis (Weighted Risk Scoring)    │
├─────────────────────────────────────────────┤
│ 1. Adversarial Detection (40% weight)      │
│    - MobileNetV2 CNN predictions            │
│    - Confidence analysis                    │
│    - Prediction uncertainty                 │
├─────────────────────────────────────────────┤
│ 2. Spam Detection (30% weight)             │
│    - Ad dimension checking                  │
│    - Brightness/contrast analysis           │
│    - Color diversity metrics                │
├─────────────────────────────────────────────┤
│ 3. Malicious Content (30% weight)          │
│    - LSB entropy (steganography)            │
│    - Pixel variance analysis                │
│    - Backdoor trigger detection             │
└─────────────────────────────────────────────┘
    ↓
Overall Risk = (Adv × 0.4) + (Spam × 0.3) + (Mal × 0.3)
    ↓
Risk Level: CRITICAL (>70), HIGH (50-70), MEDIUM (30-50), LOW (<30)
```

**Key Methods:**
- `analyze_image()` → Main analysis pipeline
- `_detect_adversarial()` → MobileNetV2 CNN with 53 conv layers, 1280-dim features
- `_detect_spam()` → Statistical pixel analysis
- `_detect_malicious_content()` → Cryptographic pattern detection
- `_calculate_overall_risk()` → Weighted scoring
- `generate_report()` → Clean formatted report

**ML Techniques Used:**
1. **Deep Learning:** MobileNetV2 pre-trained on ImageNet (1000 classes)
2. **Statistical Analysis:** Brightness, contrast, color diversity
3. **Cryptographic Analysis:** LSB entropy, pixel variance, corner patterns

---

### 4️⃣ **backend/ml_risk_analyzer.py** - ML Dataset Risk Analyzer

**Purpose:** Detect poisoning, imbalance, outliers, leakage in CSV datasets

**ML Algorithms Used:**
1. **Isolation Forest** (contamination=0.1) → Anomaly detection
2. **Z-score + IQR** → Outlier detection
3. **Correlation Matrix** → Multicollinearity & data leakage
4. **Statistical Tests** → Label noise, class imbalance
5. **Pattern Analysis** → Backdoor triggers

**8 Risk Types Detected:**
1. **Data Poisoning** (CRITICAL) - Isolation Forest anomalies
2. **Class Imbalance** (HIGH) - Min/max class ratio < 0.2
3. **Label Noise** (HIGH) - Duplicate features with different labels
4. **Multicollinearity** (MEDIUM) - Feature correlation > 0.9
5. **Data Leakage** (CRITICAL) - Feature-target correlation > 0.95
6. **Outliers** (MEDIUM) - Z-score > 3 or IQR method
7. **Missing Data** (MEDIUM) - >10% missing values
8. **Backdoor Triggers** (CRITICAL) - Repeated patterns in >15% samples

**Example Flow:**
```
CSV Upload → pandas.read_csv()
    ↓
Isolation Forest → Detect 10% anomalies
    ↓
Class Distribution → Check min/max ratio
    ↓
Correlation Matrix → Find leakage/multicollinearity
    ↓
Z-score Analysis → Detect outliers
    ↓
Risk Score = Sum of all risks (max 100)
    ↓
Training Safety: UNSAFE (>50), CAUTION (25-50), SAFE (<25)
```

---

### 5️⃣ **backend/dataset_analyzer.py** - Chart Generation & Reporting

**Purpose:** Generate 6 visualization charts and HTML reports

**Charts Generated:**
1. **Risk Pie Chart** - Distribution of risk types
2. **Class Bar Chart** - Class distribution
3. **Missing Heatmap** - Missing values by feature
4. **Outlier Box Plot** - Box plots for numeric features
5. **Risk Gauge** - Polar chart showing overall risk
6. **Correlation Heatmap** - Feature correlation matrix

**Libraries Used:**
- Matplotlib (chart generation)
- Seaborn (heatmaps)
- Base64 encoding (embed charts in HTML)

**HTML Report Includes:**
- Basic dataset info (samples, features, memory)
- Risk assessment table
- All 6 charts embedded as base64 images
- Defense recommendations

---

### 6️⃣ **backend/database.py** - SQLite Database Handler

**Purpose:** User authentication, chat history, threat tracking

**3 Tables:**

**1. users**
```sql
id INTEGER PRIMARY KEY
username TEXT UNIQUE
email TEXT UNIQUE
password_hash TEXT (Werkzeug hashing)
created_at TIMESTAMP
```

**2. chat_history**
```sql
id INTEGER PRIMARY KEY
user_id INTEGER (FK)
message TEXT
response TEXT
created_at TIMESTAMP
```

**3. threat_history**
```sql
id INTEGER PRIMARY KEY
user_id INTEGER (FK)
threat_type TEXT
risk_level TEXT
model_type TEXT
confidence INTEGER
timestamp TIMESTAMP
```

**Key Methods:**
- `create_user()` → Hash password, insert user
- `verify_user()` → Check password hash
- `save_chat()` → Store conversation
- `save_threat()` → Track detected threats
- `get_threat_history()` → Retrieve last 10 threats

---

### 7️⃣ **backend/knowledge_base.json** - Attack/Defense Database

**Structure:**
```json
{
  "attack_types": {
    "adversarial_attacks": {
      "name": "Adversarial Attacks",
      "description": "...",
      "risk_level": "critical",
      "attack_phase": "inference",
      "keywords": ["adversarial", "fgsm", "perturbation"],
      "scenarios": ["image classifier", "object detection"],
      "defenses": ["adversarial_training", "input_validation"],
      "real_world_impact": "..."
    },
    // 9 more attack types...
  },
  "defenses": {
    "adversarial_training": {
      "name": "Adversarial Training",
      "description": "...",
      "effectiveness": "high",
      "complexity": "medium",
      "implementation": "..."
    },
    // 24 more defenses...
  }
}
```

---

## 🔄 DATA FLOW DIAGRAMS

### **Text Analysis Flow:**
```
User Query → Flask /api/chat
    ↓
analysis_engine.analyze_intent()
    ↓
Keyword Matching (10 attack types)
    ↓
classify_threats() → Get attack details
    ↓
recommend_defenses() → Get top 5 defenses
    ↓
generate_response() → Format clean text
    ↓
database.save_chat() → Store in SQLite
    ↓
Return JSON to frontend
```

### **Image Analysis Flow:**
```
Image Upload (Base64) → Flask /api/chat
    ↓
image_security_analyzer.analyze_image()
    ↓
┌─────────────────────────────────────┐
│ MobileNetV2 CNN (Adversarial)       │
│ Statistical Analysis (Spam)         │
│ Cryptographic Analysis (Malicious)  │
└─────────────────────────────────────┘
    ↓
Weighted Risk Calculation
    ↓
generate_report() → Format report
    ↓
database.save_chat() → Store in SQLite
    ↓
Return JSON to frontend
```

### **Dataset Analysis Flow:**
```
CSV Upload → Flask /api/analyze-dataset
    ↓
pandas.read_csv() → Load dataframe
    ↓
ml_risk_analyzer.analyze()
    ↓
┌─────────────────────────────────────┐
│ Isolation Forest (Poisoning)        │
│ Statistical Tests (Imbalance)       │
│ Correlation Matrix (Leakage)        │
│ Z-score + IQR (Outliers)            │
└─────────────────────────────────────┘
    ↓
dataset_analyzer.generate_charts()
    ↓
6 Charts (Matplotlib/Seaborn)
    ↓
Save to session
    ↓
Return JSON with charts (base64)
    ↓
User downloads HTML report
```

---

## 🎯 KEY FEATURES

### **1. User Authentication**
- Signup with username, email, password
- Werkzeug password hashing (SHA-256)
- Session-based authentication (1 hour timeout)
- Login required decorator for protected routes

### **2. Text-Based Security Analysis**
- NLP keyword matching (10 attack types)
- Confidence scoring (50-95%)
- Model type detection (CNN, RNN, Transformer, GAN, RL)
- Domain detection (CV, NLP, Healthcare, Finance, IoT)
- Top 5 defense recommendations
- Clean formatted responses (no markdown symbols)

### **3. Image Security Analysis**
- MobileNetV2 CNN (53 conv layers, 1280-dim features)
- Adversarial detection (confidence analysis)
- Spam detection (ad dimensions, brightness, contrast)
- Malicious content (LSB entropy, backdoor triggers)
- Weighted risk scoring (40% + 30% + 30%)
- Risk levels: CRITICAL, HIGH, MEDIUM, LOW

### **4. Dataset Security Analysis**
- Isolation Forest anomaly detection
- 8 risk types (poisoning, imbalance, leakage, etc.)
- 6 visualization charts
- HTML report download
- Training safety recommendation

### **5. Chat History & Threat Tracking**
- All conversations saved to SQLite
- Threat history (last 10 threats)
- Model type tracking
- Confidence scores

### **6. Modern UI**
- Dark theme dashboard
- Landing page with project overview
- Sidebar navigation
- Real-time chat interface
- Image upload with preview
- CSV upload with drag-drop

---

## 🔬 ML/DL TECHNIQUES USED

### **Deep Learning:**
1. **MobileNetV2 CNN** (TensorFlow/Keras)
   - Pre-trained on ImageNet (1000 classes)
   - 53 convolutional layers
   - 1280-dimensional feature vectors
   - Used for adversarial detection

### **Machine Learning:**
1. **Isolation Forest** (Scikit-learn)
   - Unsupervised anomaly detection
   - Contamination = 0.1 (10% anomalies)
   - Used for data poisoning detection

2. **Statistical Analysis**
   - Z-score (outlier detection)
   - IQR method (outlier detection)
   - Correlation matrix (multicollinearity)
   - Chi-square test (class imbalance)

3. **NLP Techniques**
   - Keyword matching
   - Intent classification
   - Confidence scoring

---

## 📊 DATABASE SCHEMA

```sql
-- Users Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Chat History Table
CREATE TABLE chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    message TEXT,
    response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);

-- Threat History Table
CREATE TABLE threat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    threat_type TEXT NOT NULL,
    risk_level TEXT NOT NULL,
    model_type TEXT,
    confidence INTEGER,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

---

## 🚀 DEPLOYMENT INSTRUCTIONS

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

**Key Dependencies:**
- Flask (web framework)
- TensorFlow (deep learning)
- Scikit-learn (ML algorithms)
- Pandas (data processing)
- Matplotlib/Seaborn (visualization)
- Pillow (image processing)
- Werkzeug (password hashing)

### **2. Run Application**
```bash
python app.py
```

Server starts at: `http://localhost:5000`

### **3. Access Application**
1. Open browser → `http://localhost:5000`
2. Click "Sign up" → Create account
3. Login → Access dashboard
4. Start chatting or upload images/datasets

---

## 🔒 SECURITY FEATURES

1. **Password Security:** Werkzeug SHA-256 hashing
2. **Session Management:** 1-hour timeout, secure cookies
3. **Input Validation:** Message length limits, file type checking
4. **SQL Injection Protection:** Parameterized queries
5. **File Upload Security:** CSV/image validation, size limits
6. **Error Handling:** Try-catch blocks, user-friendly errors

---

## 📈 PERFORMANCE METRICS

- **Text Analysis:** ~100ms (keyword matching)
- **Image Analysis:** ~2-3 seconds (MobileNetV2 inference)
- **Dataset Analysis:** ~5-10 seconds (depends on CSV size)
- **Chart Generation:** ~2-3 seconds (6 charts)
- **Database Queries:** <50ms (SQLite)

---

## 🎓 USE CASES

1. **Students:** Learn ML security concepts
2. **Developers:** Quick security assessments
3. **Researchers:** Attack-defense reference
4. **Companies:** Initial threat analysis
5. **Educators:** Teaching tool for AI security

---

## 🛠️ FUTURE ENHANCEMENTS

1. Add more attack types (membership inference, gradient leakage)
2. Implement real adversarial attack generation
3. Add model robustness testing
4. Support for more file formats (JSON, Parquet)
5. Real-time threat monitoring dashboard
6. Export reports to PDF
7. Multi-language support
8. API key authentication for external integrations

---

## 📝 RESEARCH FOUNDATION

Based on: **"Security Issues and Defensive Approaches in Deep Learning Frameworks"**  
Published: Tsinghua Science and Technology, 2021

**Key Concepts:**
- Adversarial robustness
- Data poisoning detection
- Model privacy protection
- Backdoor attack mitigation
- Defense-in-depth strategies

---

## 🏆 PROJECT HIGHLIGHTS

✅ **Real ML/DL Techniques** - Not just dimension checking  
✅ **3-Part Image Analysis** - CNN + Statistical + Cryptographic  
✅ **8 Dataset Risk Types** - Isolation Forest, Z-score, Correlation  
✅ **10 Attack Types** - Comprehensive threat coverage  
✅ **25 Defense Mechanisms** - Research-based recommendations  
✅ **6 Visualization Charts** - Professional reporting  
✅ **Clean UI/UX** - Dark theme, modern design  
✅ **Full Authentication** - Secure user management  
✅ **Database Tracking** - Chat history, threat tracking  

---

## 📞 TECHNICAL SUMMARY

**Backend:** Python 3.8+, Flask 2.0+  
**Database:** SQLite 3  
**ML/DL:** TensorFlow 2.x, Scikit-learn 1.x  
**Frontend:** HTML5, CSS3, Vanilla JavaScript  
**Visualization:** Matplotlib 3.x, Seaborn 0.12+  
**Image Processing:** Pillow 9.x  
**Security:** Werkzeug password hashing  

**Total Lines of Code:** ~3,500 lines  
**Total Files:** 15 core files  
**Test Resources:** 20 CSV datasets + 7 test images  

---

**Built with ❤️ for ML Security Education**
