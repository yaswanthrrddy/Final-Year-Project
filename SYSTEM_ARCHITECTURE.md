# 🔒 ShieldML - System Architecture & Processing Theory

## 📋 PROJECT OVERVIEW

**ShieldML** is a deep learning security analysis system that detects, generates, and defends against adversarial attacks on ML/DL models. The system processes three types of inputs: text queries, images, and CSV datasets.

---

## 🏗️ SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                       │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ Landing  │  │  Login/  │  │   Chat   │  │ Analysis │  │
│  │   Page   │  │  Signup  │  │Dashboard │  │   UI     │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│              HTML5 + CSS3 + JavaScript                     │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTP/REST API (JSON)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  APPLICATION LAYER                          │
│                                                             │
│              Flask Web Server (app.py)                      │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │  • Session Management & Authentication              │  │
│  │  • Request Routing & Validation                     │  │
│  │  • Response Formatting                              │  │
│  └─────────────────────────────────────────────────────┘  │
└──────┬────────┬────────┬────────┬────────┬────────┬────────┘
       │        │        │        │        │        │
       ▼        ▼        ▼        ▼        ▼        ▼
┌──────────────────────────────────────────────────────────────┐
│                    PROCESSING LAYER                          │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Text    │  │  Image   │  │  Dataset │  │ Attack & │   │
│  │Processing│  │Processing│  │Processing│  │ Defense  │   │
│  │  Engine  │  │  Engine  │  │  Engine  │  │  Engine  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│       │             │             │             │           │
│       │             │             │             │           │
│  ┌────▼────┐   ┌────▼────┐   ┌────▼────┐   ┌────▼────┐   │
│  │   NLP   │   │MobileNet│   │Isolation│   │  FGSM   │   │
│  │Keyword  │   │V2 CNN   │   │ Forest  │   │Generator│   │
│  │Matching │   │ImageNet │   │Anomaly  │   │Defense  │   │
│  └─────────┘   └─────────┘   └─────────┘   └─────────┘   │
└──────────────────────────────────────────────────────────────┘
       │             │             │             │
       ▼             ▼             ▼             ▼
┌──────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  Knowledge   │  │   SQLite     │  │  Pre-trained │     │
│  │     Base     │  │   Database   │  │    Models    │     │
│  │              │  │              │  │              │     │
│  │ 10 Attacks   │  │ Users, Chat  │  │  MobileNetV2 │     │
│  │ 25 Defenses  │  │   History    │  │   ImageNet   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔄 TEXT PROCESSING PIPELINE

### Input: User Text Query

**Example:** "How to protect my CNN from adversarial attacks?"

### Processing Flow:

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: TEXT PREPROCESSING                                  │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Lowercase conversion: "how to protect my cnn..."
    ├─► Tokenization: ["how", "to", "protect", "my", "cnn", ...]
    └─► Remove stopwords (optional)

┌─────────────────────────────────────────────────────────────┐
│ STEP 2: INTENT EXTRACTION                                   │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Model Type Detection
    │   • Keywords: ["cnn", "convolutional", "resnet", "vgg"]
    │   • Result: model_type = "CNN"
    │
    ├─► Domain Detection
    │   • Keywords: ["image", "vision", "object detection"]
    │   • Result: domain = "computer_vision"
    │
    └─► Threat Detection
        • Keywords: ["adversarial", "attack", "protect"]
        • Result: threats = ["adversarial_attacks"]

┌─────────────────────────────────────────────────────────────┐
│ STEP 3: KNOWLEDGE BASE LOOKUP                               │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Load attack details from knowledge_base.json
    │   {
    │     "adversarial_attacks": {
    │       "name": "Adversarial Attacks",
    │       "description": "...",
    │       "risk_level": "critical",
    │       "defenses": ["adversarial_training", "input_validation"]
    │     }
    │   }
    │
    └─► Map to defense mechanisms
        • adversarial_training
        • defensive_distillation
        • input_validation
        • gradient_regularization
        • ensemble_methods

┌─────────────────────────────────────────────────────────────┐
│ STEP 4: CONFIDENCE CALCULATION                              │
└─────────────────────────────────────────────────────────────┘
    │
    └─► Formula: (matched_keywords / total_keywords) × 100
        • Matched: 3 keywords (adversarial, attack, cnn)
        • Total: 5 keywords in database
        • Confidence: (3/5) × 100 = 60%
        • Clamped: min(95, max(50, 60)) = 60%

┌─────────────────────────────────────────────────────────────┐
│ STEP 5: RESPONSE GENERATION                                 │
└─────────────────────────────────────────────────────────────┘
    │
    └─► Format structured response:
        • Header: Analysis time, domain, model type, confidence
        • Threats: Detailed attack information
        • Defenses: Top 5 defense mechanisms
        • Recommendations: Implementation steps

┌─────────────────────────────────────────────────────────────┐
│ OUTPUT: Formatted Security Analysis Report                  │
└─────────────────────────────────────────────────────────────┘
```

### Algorithm Pseudocode:

```python
def process_text(user_query):
    # Step 1: Preprocess
    query_lower = user_query.lower()
    
    # Step 2: Extract intent
    model_type = detect_model_type(query_lower)
    domain = detect_domain(query_lower)
    threats = detect_threats(query_lower)
    
    # Step 3: Knowledge base lookup
    threat_details = []
    for threat_id in threats:
        threat_details.append(knowledge_base[threat_id])
    
    # Step 4: Calculate confidence
    confidence = calculate_confidence(query_lower, threats)
    
    # Step 5: Map to defenses
    defenses = recommend_defenses(threats)
    
    # Step 6: Generate response
    response = generate_response(threat_details, defenses, confidence)
    
    return response
```

---

## 🖼️ IMAGE PROCESSING PIPELINE

### Input: Image (Base64 encoded)

### Processing Flow:

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: IMAGE DECODING & PREPROCESSING                      │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Base64 decode → Binary data
    ├─► PIL Image.open() → RGB image object
    ├─► Extract metadata: width, height, format, mode
    └─► Resize to 224×224 for CNN input

┌─────────────────────────────────────────────────────────────┐
│ STEP 2: ADVERSARIAL DETECTION (40% weight)                  │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Deep Learning Analysis (MobileNetV2)
    │   │
    │   ├─► Preprocess: normalize to [-1, 1]
    │   ├─► Forward pass through 53 conv layers
    │   ├─► Extract 1280-dim feature vector
    │   ├─► Softmax classification (1000 classes)
    │   └─► Get top-3 predictions with confidence
    │
    ├─► Confidence Analysis
    │   │
    │   ├─► Top confidence < 0.5 → +40 risk points
    │   ├─► Confidence gap < 0.1 → +30 risk points
    │   └─► Unusual prediction → +20 risk pointsC
    │
    └─► Risk Score: 0-100 (adversarial likelihood)

┌─────────────────────────────────────────────────────────────┐
│ STEP 3: SPAM DETECTION (30% weight)                         │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Dimension Analysis
    │   • Check against ad sizes: (728×90), (300×250), etc.
    │   • Ad size match → +35 risk points
    │
    ├─► Aspect Ratio Analysis
    │   • Calculate: width / height
    │   • Unusual ratio (>4 or <0.25) → +25 risk points
    │
    ├─► Statistical Analysis
    │   │
    │   ├─► Brightness: mean(pixel_values)
    │   │   • Very bright (>200) → +15 risk points
    │   │
    │   ├─► Contrast: std(pixel_values)
    │   │   • High contrast (>75) → +15 risk points
    │   │
    │   └─► Color Diversity: unique_colors / total_pixels
    │       • Low diversity (<1%) → +10 risk points
    │
    └─► Risk Score: 0-100 (spam likelihood)

┌─────────────────────────────────────────────────────────────┐
│ STEP 4: MALICIOUS CONTENT DETECTION (30% weight)            │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Steganography Detection
    │   • Extract LSB (Least Significant Bits)
    │   • Calculate entropy: -Σ(p × log₂(p))
    │   • High LSB entropy (>0.9) → +30 risk points
    │
    ├─► Pixel Variance Analysis
    │   • Calculate variance across all pixels
    │   • Very low variance (<10) → +20 risk points
    │
    └─► Backdoor Trigger Detection
        • Extract corner patches (10×10)
        • Calculate std deviation
        • Suspicious pattern (std < 5) → +25 risk points

┌─────────────────────────────────────────────────────────────┐
│ STEP 5: WEIGHTED RISK AGGREGATION                           │
└─────────────────────────────────────────────────────────────┘
    │
    └─► Overall Risk = (Adversarial × 0.4) + 
                       (Spam × 0.3) + 
                       (Malicious × 0.3)
        
        Risk Levels:
        • CRITICAL: >70
        • HIGH: 50-70
        • MEDIUM: 30-50
        • LOW: <30

┌─────────────────────────────────────────────────────────────┐
│ OUTPUT: Comprehensive Security Report                       │
└─────────────────────────────────────────────────────────────┘
```

### MobileNetV2 Architecture:

```
Input Image (224×224×3)
    ↓
Initial Conv Layer (32 filters)
    ↓
Inverted Residual Blocks (×17)
│  ├─► 1×1 Conv (expansion)
│  ├─► 3×3 Depthwise Conv
│  ├─► 1×1 Conv (projection)
│  └─► Skip connection
    ↓
Final Conv Layer (1280 filters)
    ↓
Global Average Pooling
    ↓
Fully Connected (1000 classes)
    ↓
Softmax Activation
    ↓
Predictions + Confidence Scores
```

---

## 📊 CSV DATASET PROCESSING PIPELINE

### Input: CSV File Upload

### Processing Flow:

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: DATA LOADING & VALIDATION                           │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Read CSV with pandas
    ├─► Handle encoding (UTF-8, Latin-1)
    ├─► Skip bad lines
    ├─► Validate: rows > 0, columns > 0
    └─► Extract basic info: shape, dtypes, memory

┌─────────────────────────────────────────────────────────────┐
│ STEP 2: DATA POISONING DETECTION (Isolation Forest)         │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Select numeric features only
    ├─► Fill missing values with mean
    ├─► Standardize: (x - μ) / σ
    │
    ├─► Isolation Forest Algorithm
    │   │
    │   ├─► Build random trees (n_estimators=100)
    │   ├─► Randomly select features
    │   ├─► Randomly split on feature values
    │   ├─► Calculate path length for each sample
    │   └─► Anomaly score = 2^(-path_length / c)
    │
    ├─► Contamination = 0.1 (expect 10% anomalies)
    ├─► Predictions: -1 (anomaly), +1 (normal)
    │
    └─► If anomalies > 5% → CRITICAL risk

┌─────────────────────────────────────────────────────────────┐
│ STEP 3: CLASS IMBALANCE DETECTION                           │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Identify target column (last column)
    ├─► Count samples per class
    ├─► Calculate ratio: min_count / max_count
    │
    └─► If ratio < 0.2 → HIGH risk
        Example: Class A=100, Class B=10
        Ratio = 10/100 = 0.1 → Severe imbalance

┌─────────────────────────────────────────────────────────────┐
│ STEP 4: OUTLIER DETECTION (Z-score + IQR)                   │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Z-score Method
    │   • Calculate: z = (x - μ) / σ
    │   • Outlier if |z| > 3
    │
    ├─► IQR Method
    │   • Q1 = 25th percentile
    │   • Q3 = 75th percentile
    │   • IQR = Q3 - Q1
    │   • Outlier if x < Q1 - 1.5×IQR or x > Q3 + 1.5×IQR
    │
    └─► If outliers > 5% → MEDIUM risk

┌─────────────────────────────────────────────────────────────┐
│ STEP 5: DATA LEAKAGE DETECTION (Correlation)                │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Calculate correlation matrix
    │   • Pearson correlation: ρ = cov(X,Y) / (σₓ × σᵧ)
    │
    ├─► Multicollinearity Check
    │   • Find feature pairs with |ρ| > 0.9
    │   • High correlation → redundant features
    │
    └─► Data Leakage Check
        • Calculate feature-target correlation
        • If |ρ| > 0.95 → CRITICAL risk
        • Feature contains target information

┌─────────────────────────────────────────────────────────────┐
│ STEP 6: LABEL NOISE DETECTION                               │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Find duplicate feature rows
    ├─► Check if labels differ for duplicates
    │
    └─► If noise > 2% → HIGH risk
        Example: Same features, different labels
        [1, 2, 3] → Label A
        [1, 2, 3] → Label B (inconsistent!)

┌─────────────────────────────────────────────────────────────┐
│ STEP 7: BACKDOOR TRIGGER DETECTION                          │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Analyze value frequency per feature
    ├─► Check if same value appears in >15% samples
    │
    └─► If 2+ features have repeated patterns → CRITICAL risk
        Example: Feature X = 999 in 20% of samples
        Possible backdoor trigger value

┌─────────────────────────────────────────────────────────────┐
│ STEP 8: RISK AGGREGATION & VISUALIZATION                    │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Sum all risk scores (max 100)
    ├─► Determine training safety:
    │   • UNSAFE: score > 50
    │   • CAUTION: score 25-50
    │   • SAFE: score < 25
    │
    └─► Generate 6 charts:
        • Risk pie chart
        • Class distribution bar chart
        • Missing values heatmap
        • Outlier box plots
        • Risk gauge
        • Correlation heatmap

┌─────────────────────────────────────────────────────────────┐
│ OUTPUT: Risk Analysis + Visualizations + HTML Report        │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚔️ ADVERSARIAL ATTACK GENERATION (FGSM)

### Mathematical Foundation:

**FGSM (Fast Gradient Sign Method):**

```
x_adv = x + ε × sign(∇ₓ J(θ, x, y))

Where:
• x = original input image
• x_adv = adversarial image
• ε = perturbation magnitude (0.01)
• ∇ₓ J = gradient of loss w.r.t. input
• sign() = sign function (-1, 0, +1)
• θ = model parameters
• y = true label
```

### Processing Flow:

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: FORWARD PASS                                        │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Input: Original image x
    ├─► Preprocess: normalize to [-1, 1]
    ├─► Forward through MobileNetV2
    └─► Get predictions: f(x)

┌─────────────────────────────────────────────────────────────┐
│ STEP 2: LOSS CALCULATION                                    │
└─────────────────────────────────────────────────────────────┘
    │
    └─► Loss = CrossEntropy(f(x), f(x))
        • Self-supervised loss
        • Maximizes prediction uncertainty

┌─────────────────────────────────────────────────────────────┐
│ STEP 3: GRADIENT COMPUTATION                                │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Use TensorFlow GradientTape
    ├─► Calculate: ∇ₓ Loss
    └─► Get gradient for each pixel

┌─────────────────────────────────────────────────────────────┐
│ STEP 4: PERTURBATION GENERATION                             │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Apply sign function: sign(∇ₓ Loss)
    ├─► Scale by epsilon: ε × sign(∇ₓ Loss)
    └─► Add to original: x_adv = x + perturbation

┌─────────────────────────────────────────────────────────────┐
│ STEP 5: CLIPPING                                            │
└─────────────────────────────────────────────────────────────┘
    │
    └─► Clip values to valid range: [0, 255]
        Ensures image remains valid

┌─────────────────────────────────────────────────────────────┐
│ STEP 6: EVALUATION                                          │
└─────────────────────────────────────────────────────────────┘
    │
    ├─► Predict on original: f(x) → class A, confidence 92%
    ├─► Predict on adversarial: f(x_adv) → class B, confidence 68%
    ├─► Calculate confidence drop: 92% - 68% = 24%
    └─► Attack success: class A ≠ class B

┌─────────────────────────────────────────────────────────────┐
│ OUTPUT: Original + Adversarial Images + Metrics             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛡️ DEFENSE SIMULATION

### Three Defense Mechanisms:

**1. JPEG Compression**
```
Theory: Removes high-frequency adversarial perturbations
Process: Save image as JPEG with quality=75
Effect: Smooths noise while preserving content
```

**2. Gaussian Blur**
```
Theory: Spatial smoothing reduces sharp perturbations
Process: Apply Gaussian kernel with radius=1
Formula: G(x,y) = (1/2πσ²) × e^(-(x²+y²)/2σ²)
Effect: Blurs adversarial noise
```

**3. Bit Depth Reduction**
```
Theory: Reduces color precision, removes fine perturbations
Process: Quantize from 8-bit to 6-bit
Formula: x_reduced = (x // 4) × 4
Effect: Removes 2 LSBs containing adversarial noise
```

---

## 📈 ROBUSTNESS SCORING

### Formula:

```
Overall Score = Σ(Component_i × Weight_i)

Components:
1. Adversarial Resistance (35%)
   Score = 100 - adversarial_risk

2. Data Quality (30%)
   Score = 100 - dataset_risk

3. Model Confidence (20%)
   Score = prediction_confidence × 100

4. Defense Coverage (15%)
   Score = min(100, num_defenses × 20)

Risk Level:
• LOW: 80-100
• MEDIUM: 60-79
• HIGH: 40-59
• CRITICAL: 0-39
```

---

## 🎯 KEY ALGORITHMS SUMMARY

| Component | Algorithm | Purpose |
|-----------|-----------|---------|
| Text Processing | NLP Keyword Matching | Threat detection |
| Image Analysis | MobileNetV2 CNN | Adversarial detection |
| Dataset Analysis | Isolation Forest | Anomaly detection |
| Outlier Detection | Z-score + IQR | Statistical outliers |
| Leakage Detection | Correlation Matrix | Feature-target correlation |
| Attack Generation | FGSM | Adversarial examples |
| Defense | JPEG/Blur/Bit-depth | Perturbation removal |
| Scoring | Weighted Average | Robustness metric |

---

## 💡 THEORETICAL FOUNDATIONS

**Adversarial ML Theory:**
- Small perturbations can fool deep neural networks
- Gradient-based attacks exploit model sensitivity
- Defense-in-depth requires multiple layers

**Anomaly Detection Theory:**
- Isolation Forest isolates anomalies with fewer splits
- Statistical methods detect distribution outliers
- Correlation reveals hidden relationships

**Robustness Theory:**
- Robustness = Accuracy + Adversarial Resistance
- Trade-off between clean accuracy and robust accuracy
- Multi-component scoring provides holistic view

---

**Document Version:** 2.0  
**Focus:** System Architecture + Processing Theory  
**Pages:** 12
