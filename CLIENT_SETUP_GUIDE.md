# 🚀 ShieldML - Client System Setup Guide

## ✅ REQUIREMENTS.TXT VERIFICATION

Your `requirements.txt` is **COMPLETE** and ready for client deployment.

**All dependencies included:**
```
Flask==3.0.0           # Web framework
flask-cors==4.0.0      # CORS handling
Werkzeug==3.0.0        # Security utilities
Pillow==10.1.0         # Image processing
pandas==2.1.3          # Data manipulation
matplotlib==3.8.2      # Visualization
seaborn==0.13.0        # Statistical plots
numpy==1.26.2          # Numerical computing
tensorflow==2.15.0     # Deep learning (MobileNetV2)
scikit-learn==1.3.2    # ML algorithms (Isolation Forest)
scipy==1.11.4          # Scientific computing
```

---

## 📋 CLIENT SYSTEM SETUP INSTRUCTIONS

### Step 1: Prerequisites Check

**Required:**
- Python 3.8 or higher
- pip (Python package manager)
- 2GB free disk space
- Internet connection (for first-time setup)

**Check Python version:**
```bash
python --version
# Should show: Python 3.8.x or higher
```

---

### Step 2: Create Virtual Environment

**Windows:**
```bash
# Navigate to project folder
cd Security_app

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

**Linux/Mac:**
```bash
# Navigate to project folder
cd Security_app

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

**Verification:**
- Command prompt should show `(venv)` prefix
- Example: `(venv) C:\Security_app>`

---

### Step 3: Install Dependencies

```bash
# Ensure venv is activated (you should see (venv) prefix)
pip install -r requirements.txt
```

**Installation time:** 5-10 minutes (TensorFlow is large ~500MB)

**Expected output:**
```
Collecting Flask==3.0.0
Downloading Flask-3.0.0...
Installing collected packages: Flask, flask-cors, Werkzeug...
Successfully installed Flask-3.0.0 flask-cors-4.0.0 ...
```

---

### Step 4: Verify Installation

```bash
# Check all packages installed
pip list
```

**Should show all 11 packages with correct versions**

---

### Step 5: Run Application

```bash
# Ensure venv is activated
python app.py
```

**Expected output:**
```
============================================================
SecureAI - Deep Learning Security Analysis System
============================================================
Server starting...
Access at: http://localhost:5000
============================================================

 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

---

### Step 6: Access Application

**Open browser:**
```
http://localhost:5000
```

**You should see:**
- Landing page with project overview
- "Sign up" and "Login" buttons

---

## 🔧 TROUBLESHOOTING

### Issue 1: TensorFlow Installation Fails

**Windows:**
```bash
# Install Microsoft Visual C++ Redistributable first
# Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe

# Then retry
pip install tensorflow==2.15.0
```

**Mac (M1/M2):**
```bash
# Use tensorflow-macos instead
pip uninstall tensorflow
pip install tensorflow-macos==2.15.0
```

---

### Issue 2: "No module named 'flask'"

**Solution:**
```bash
# Ensure venv is activated
# You should see (venv) prefix

# If not activated:
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Then reinstall
pip install -r requirements.txt
```

---

### Issue 3: Port 5000 Already in Use

**Solution:**
```bash
# Edit app.py, change last line:
app.run(debug=True, host='0.0.0.0', port=5001)

# Then access at:
http://localhost:5001
```

---

### Issue 4: SQLite Database Error

**Solution:**
```bash
# Delete existing database
del security_app.db  # Windows
rm security_app.db   # Linux/Mac

# Restart application (will auto-create new database)
python app.py
```

---

## 📦 OFFLINE INSTALLATION (No Internet)

### Step 1: Download Packages on Internet-Connected System

```bash
# Create downloads folder
mkdir packages

# Download all packages
pip download -r requirements.txt -d packages
```

### Step 2: Transfer to Client System

- Copy entire `packages` folder to client system
- Copy `Security_app` folder to client system

### Step 3: Install from Local Packages

```bash
# On client system
cd Security_app
python -m venv venv
venv\Scripts\activate  # Windows
pip install --no-index --find-links=packages -r requirements.txt
```

---

## 🎯 DEPLOYMENT CHECKLIST

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] All 11 packages installed
- [ ] No error messages during installation
- [ ] Application starts without errors
- [ ] Can access http://localhost:5000
- [ ] Landing page loads correctly
- [ ] Can create user account
- [ ] Can login successfully

---

## 💾 DISK SPACE REQUIREMENTS

| Component | Size |
|-----------|------|
| Python packages | ~1.5 GB |
| Virtual environment | ~200 MB |
| Project files | ~50 MB |
| Database (runtime) | ~10 MB |
| **Total** | **~1.8 GB** |

---

## ⚡ PERFORMANCE REQUIREMENTS

**Minimum:**
- CPU: Dual-core 2.0 GHz
- RAM: 4 GB
- Disk: 2 GB free space

**Recommended:**
- CPU: Quad-core 2.5 GHz
- RAM: 8 GB
- Disk: 5 GB free space
- GPU: Optional (speeds up TensorFlow)

---

## 🔒 SECURITY NOTES

**For Production Deployment:**

1. Change secret key in `app.py`:
```python
app.secret_key = 'your-secure-random-key-here'
```

2. Disable debug mode:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

3. Use HTTPS (not HTTP)

4. Set up firewall rules

---

## ✅ FINAL VERIFICATION

**Test all features:**

1. **Text Analysis:**
   - Type: "How to protect CNN from adversarial attacks?"
   - Should get threat analysis + defenses

2. **Image Analysis:**
   - Upload any image
   - Should get security report

3. **Dataset Analysis:**
   - Upload CSV file from `test_datasets/`
   - Should get risk analysis + charts

4. **Attack Generation:**
   - Upload image
   - Click "Generate Attack"
   - Should see original vs adversarial

5. **Defense Simulation:**
   - Upload image
   - Click "Apply Defense"
   - Should see before/after

---

## 📞 SUPPORT

**If issues persist:**

1. Check Python version: `python --version`
2. Check pip version: `pip --version`
3. Verify venv activated: Look for `(venv)` prefix
4. Check error logs in terminal
5. Ensure all files present in project folder

---

**Your requirements.txt is COMPLETE and READY for client deployment! ✅**
