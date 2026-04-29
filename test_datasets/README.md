# 🛡️ ShieldML Test Datasets - Complete Collection

## 📊 20 Security Attack Datasets for ML Testing

### Training Phase Attacks (1-7)

**01. adversarial_attacks_dataset.csv**
- Multiple attack types: FGSM, PGD, DeepFool, Poisoning, Backdoor
- Detects: Adversarial perturbations, data poisoning, backdoor triggers

**02. label_flipping_dataset.csv**
- Label flipping attack simulation
- Detects: Label noise, training data corruption

**03. membership_inference_dataset.csv**
- Privacy attack via overfitting
- Detects: Training set exposure, privacy leakage

**04. model_extraction_dataset.csv**
- Model stealing via repeated queries
- Detects: API abuse, model theft attempts

**05. sample_poisoned_dataset.csv**
- Extreme outlier poisoning (999.9, -999.9)
- Detects: Anomalous samples, data integrity issues

**06. sample_imbalanced_dataset.csv**
- Severe class imbalance (20:2 ratio)
- Detects: Biased training, poor minority performance

**07. sample_backdoor_dataset.csv**
- Backdoor trigger patterns (value 99)
- Detects: Trojan attacks, hidden malicious behavior

### Inference Phase Attacks (8-12)

**08. gradient_masking.csv**
- Gradient obfuscation attack
- Detects: Defense evasion, masked gradients

**09. trojan_attack.csv**
- Trojan trigger causing misclassification
- Detects: Targeted backdoor attacks

**10. evasion_attack.csv**
- Small perturbations for evasion
- Detects: Adversarial examples at inference

**11. byzantine_attack.csv**
- Byzantine worker attacks in federated learning
- Detects: Malicious worker contributions

**12. sybil_attack.csv**
- Fake identities submitting same data
- Detects: Identity fraud, duplicate attacks

### Data Quality Issues (13-19)

**13. clean_baseline.csv**
- Clean dataset (no attacks)
- Expected: LOW RISK, safe for training

**14. feature_collision.csv**
- Same features, different labels
- Detects: Label noise, inconsistent labeling

**15. missing_data_attack.csv**
- Strategic missing values
- Detects: Non-random missing patterns

**16. adversarial_patch.csv**
- Physical-world patch attacks
- Detects: Patch-based perturbations

**17. overfitting_indicators.csv**
- High train accuracy, low test accuracy
- Detects: Overfitting, poor generalization

**18. data_leakage.csv**
- Future information in features
- Detects: Data leakage, perfect correlation

**19. multicollinearity.csv**
- All features perfectly correlated
- Detects: Redundant features, multicollinearity

### Combined Attacks (20)

**20. combined_attacks.csv**
- Multiple attack types in one dataset
- Detects: All attack categories simultaneously

---

## 🎯 Quick Test Guide

### 1. Start ShieldML
```bash
cd d:\Security_app
python app.py
```

### 2. Login to Dashboard
- Create account or login
- Navigate to chat interface

### 3. Upload Dataset
- Click "📊 Analyze CSV Dataset"
- Select any dataset from `test_datasets/`
- View ML-based analysis

---

## 📈 Expected Detection Results

| Dataset | Risk Level | Primary Detection | ML Technique |
|---------|-----------|------------------|--------------|
| 01 | CRITICAL | Multiple attacks | Isolation Forest |
| 02 | HIGH | Label noise | Statistical test |
| 03 | HIGH | Privacy leak | Confidence analysis |
| 04 | CRITICAL | Model theft | Pattern detection |
| 05 | CRITICAL | Poisoning | Outlier detection |
| 06 | HIGH | Imbalance | Distribution analysis |
| 07 | CRITICAL | Backdoor | Trigger detection |
| 08 | MEDIUM | Gradient masking | Pattern analysis |
| 09 | CRITICAL | Trojan | Trigger detection |
| 10 | HIGH | Evasion | Perturbation detection |
| 11 | CRITICAL | Byzantine | Anomaly detection |
| 12 | HIGH | Sybil | Duplicate detection |
| 13 | LOW | Clean | No risks |
| 14 | HIGH | Collision | Label consistency |
| 15 | MEDIUM | Missing data | Pattern analysis |
| 16 | HIGH | Patch attack | Outlier detection |
| 17 | MEDIUM | Overfitting | Accuracy gap |
| 18 | CRITICAL | Data leakage | Correlation analysis |
| 19 | MEDIUM | Multicollinearity | Correlation matrix |
| 20 | CRITICAL | Combined | Multiple techniques |

---

## 🛡️ Defense Recommendations

Each dataset triggers specific ML-based suggestions:

**For Poisoning/Outliers:**
- Isolation Forest filtering
- Robust loss functions (Huber)
- Outlier removal (Z-score > 3)

**For Imbalance:**
- SMOTE oversampling
- Class weights
- Focal loss

**For Label Noise:**
- Confident learning (cleanlab)
- Label smoothing
- Cross-validation

**For Backdoors:**
- Activation clustering
- Neural cleanse
- Fine pruning

**For Privacy:**
- Differential privacy
- Output perturbation
- Confidence thresholding

**For Leakage:**
- Feature correlation check
- Temporal validation
- Remove high-correlation features

---

## 📊 Client Demo Flow

1. **Start with Clean (13)** - Show LOW RISK baseline
2. **Upload Poisoned (05)** - Show CRITICAL detection
3. **Upload Imbalanced (06)** - Show HIGH RISK with suggestions
4. **Upload Combined (20)** - Show multiple attack detection
5. **Upload any others** - Demonstrate comprehensive coverage

---

## 🔬 Technical Details

**ML Algorithms Used:**
- Isolation Forest (anomaly detection)
- Z-score + IQR (outlier detection)
- Statistical tests (label noise)
- Correlation analysis (leakage, multicollinearity)
- Pattern recognition (backdoors, triggers)
- Distribution analysis (imbalance)

**Metrics Calculated:**
- Risk score (0-100)
- Confidence level (%)
- Training safety (SAFE/CAUTION/UNSAFE)
- Affected sample count
- Specific attack indicators

---

**All 20 datasets ready for client demonstration and testing!**
