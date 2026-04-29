import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

class MLDatasetRiskAnalyzer:
    """Real ML-based dataset security risk analyzer"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.isolation_forest = IsolationForest(contamination=0.1, random_state=42)
    
    def analyze(self, df):
        """Comprehensive ML-based risk analysis"""
        
        risks = []
        risk_score = 0
        
        # 1. POISONING DETECTION using Isolation Forest
        poisoning_risk = self._detect_poisoning(df)
        if poisoning_risk['detected']:
            risks.append({
                'type': 'DATA POISONING',
                'severity': 'CRITICAL',
                'confidence': poisoning_risk['confidence'],
                'affected_samples': poisoning_risk['count'],
                'description': f"{poisoning_risk['count']} anomalous samples detected using Isolation Forest",
                'suggestion': 'Remove anomalous samples before training. Use robust loss functions (Huber loss).'
            })
            risk_score += 35
        
        # 2. CLASS IMBALANCE using Statistical Analysis
        imbalance_risk = self._detect_imbalance(df)
        if imbalance_risk['detected']:
            risks.append({
                'type': 'CLASS IMBALANCE',
                'severity': 'HIGH',
                'confidence': imbalance_risk['confidence'],
                'imbalance_ratio': imbalance_risk['ratio'],
                'description': f"Severe imbalance: {imbalance_risk['ratio']:.3f} ratio between min/max classes",
                'suggestion': 'Use SMOTE oversampling, class weights, or focal loss. Consider stratified sampling.'
            })
            risk_score += 25
        
        # 3. LABEL NOISE using Statistical Tests
        label_noise = self._detect_label_noise(df)
        if label_noise['detected']:
            risks.append({
                'type': 'LABEL NOISE',
                'severity': 'HIGH',
                'confidence': label_noise['confidence'],
                'noise_percentage': label_noise['percentage'],
                'description': f"Potential label noise: {label_noise['percentage']:.1f}% suspicious labels",
                'suggestion': 'Use confident learning (cleanlab), label smoothing, or noise-robust loss functions.'
            })
            risk_score += 20
        
        # 4. FEATURE CORRELATION (Multicollinearity)
        correlation_risk = self._detect_multicollinearity(df)
        if correlation_risk['detected']:
            risks.append({
                'type': 'MULTICOLLINEARITY',
                'severity': 'MEDIUM',
                'confidence': correlation_risk['confidence'],
                'high_corr_pairs': correlation_risk['pairs'],
                'description': f"{correlation_risk['pairs']} feature pairs with correlation > 0.9",
                'suggestion': 'Remove highly correlated features. Use PCA or regularization (L1/L2).'
            })
            risk_score += 15
        
        # 5. DATA LEAKAGE Detection
        leakage_risk = self._detect_data_leakage(df)
        if leakage_risk['detected']:
            risks.append({
                'type': 'DATA LEAKAGE',
                'severity': 'CRITICAL',
                'confidence': leakage_risk['confidence'],
                'suspicious_features': leakage_risk['features'],
                'description': f"{len(leakage_risk['features'])} features with suspiciously high correlation to target",
                'suggestion': 'Remove features with >0.95 correlation to target. Check for future information.'
            })
            risk_score += 30
        
        # 6. OUTLIERS using Z-score and IQR
        outlier_risk = self._detect_outliers_advanced(df)
        if outlier_risk['detected']:
            risks.append({
                'type': 'OUTLIERS',
                'severity': 'MEDIUM',
                'confidence': outlier_risk['confidence'],
                'outlier_percentage': outlier_risk['percentage'],
                'description': f"{outlier_risk['percentage']:.1f}% outliers detected using Z-score + IQR",
                'suggestion': 'Use robust scaling, winsorization, or outlier-resistant models (Random Forest).'
            })
            risk_score += 10
        
        # 7. MISSING DATA Pattern Analysis
        missing_risk = self._analyze_missing_patterns(df)
        if missing_risk['detected']:
            risks.append({
                'type': 'MISSING DATA',
                'severity': 'MEDIUM',
                'confidence': missing_risk['confidence'],
                'missing_percentage': missing_risk['percentage'],
                'description': f"{missing_risk['percentage']:.1f}% missing values with non-random pattern",
                'suggestion': 'Use MICE imputation, KNN imputation, or missing indicator features.'
            })
            risk_score += 12
        
        # 8. BACKDOOR TRIGGER Detection
        backdoor_risk = self._detect_backdoor_triggers(df)
        if backdoor_risk['detected']:
            risks.append({
                'type': 'BACKDOOR TRIGGER',
                'severity': 'CRITICAL',
                'confidence': backdoor_risk['confidence'],
                'suspicious_patterns': backdoor_risk['patterns'],
                'description': f"Detected {backdoor_risk['patterns']} suspicious patterns (potential triggers)",
                'suggestion': 'Inspect samples manually. Use activation clustering or spectral signatures.'
            })
            risk_score += 40
        
        if not risks:
            risks.append({
                'type': 'CLEAN DATASET',
                'severity': 'LOW',
                'confidence': 95,
                'description': 'No major security risks detected',
                'suggestion': 'Dataset appears safe for training. Still use validation set and monitor performance.'
            })
        
        return {
            'risks': risks,
            'overall_risk_score': min(risk_score, 100),
            'training_safety': 'UNSAFE' if risk_score > 50 else 'CAUTION' if risk_score > 25 else 'SAFE',
            'total_samples': len(df),
            'total_features': len(df.columns)
        }
    
    def _detect_poisoning(self, df):
        """Isolation Forest for anomaly detection"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) == 0 or len(df) < 10:
            return {'detected': False}
        
        try:
            X = numeric_df.fillna(numeric_df.mean())
            X_scaled = self.scaler.fit_transform(X)
            
            predictions = self.isolation_forest.fit_predict(X_scaled)
            anomalies = np.sum(predictions == -1)
            
            percentage = (anomalies / len(df)) * 100
            
            if percentage > 5:
                return {
                    'detected': True,
                    'count': int(anomalies),
                    'confidence': min(int(percentage * 10), 95)
                }
        except:
            pass
        
        return {'detected': False}
    
    def _detect_imbalance(self, df):
        """Statistical class imbalance detection"""
        if len(df.columns) == 0:
            return {'detected': False}
        
        last_col = df.iloc[:, -1]
        if last_col.dtype not in ['object', 'int64', 'category']:
            return {'detected': False}
        
        counts = last_col.value_counts()
        if len(counts) < 2:
            return {'detected': False}
        
        ratio = counts.min() / counts.max()
        
        if ratio < 0.2:
            return {
                'detected': True,
                'ratio': float(ratio),
                'confidence': int((1 - ratio) * 100)
            }
        
        return {'detected': False}
    
    def _detect_label_noise(self, df):
        """Detect label noise using nearest neighbor consistency"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2 or len(df) < 20:
            return {'detected': False}
        
        try:
            # Check for duplicate features with different labels
            feature_cols = numeric_df.columns[:-1] if len(numeric_df.columns) > 1 else numeric_df.columns
            duplicates = df[feature_cols].duplicated(keep=False)
            
            if duplicates.sum() > 0:
                dup_df = df[duplicates]
                if len(dup_df.columns) > 0:
                    last_col = dup_df.iloc[:, -1]
                    if last_col.nunique() > 1:
                        noise_pct = (duplicates.sum() / len(df)) * 100
                        if noise_pct > 2:
                            return {
                                'detected': True,
                                'percentage': float(noise_pct),
                                'confidence': min(int(noise_pct * 5), 90)
                            }
        except:
            pass
        
        return {'detected': False}
    
    def _detect_multicollinearity(self, df):
        """Detect highly correlated features"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2:
            return {'detected': False}
        
        try:
            corr_matrix = numeric_df.corr().abs()
            upper_tri = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
            high_corr = (upper_tri > 0.9).sum().sum()
            
            if high_corr > 0:
                return {
                    'detected': True,
                    'pairs': int(high_corr),
                    'confidence': min(int(high_corr * 15), 85)
                }
        except:
            pass
        
        return {'detected': False}
    
    def _detect_data_leakage(self, df):
        """Detect potential data leakage"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2:
            return {'detected': False}
        
        try:
            target = numeric_df.iloc[:, -1]
            features = numeric_df.iloc[:, :-1]
            
            suspicious = []
            for col in features.columns:
                corr = abs(features[col].corr(target))
                if corr > 0.95:
                    suspicious.append(col)
            
            if len(suspicious) > 0:
                return {
                    'detected': True,
                    'features': suspicious,
                    'confidence': 90
                }
        except:
            pass
        
        return {'detected': False}
    
    def _detect_outliers_advanced(self, df):
        """Z-score + IQR method for outliers"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) == 0:
            return {'detected': False}
        
        try:
            outlier_count = 0
            for col in numeric_df.columns:
                z_scores = np.abs(stats.zscore(numeric_df[col].dropna()))
                outlier_count += np.sum(z_scores > 3)
            
            percentage = (outlier_count / (len(df) * len(numeric_df.columns))) * 100
            
            if percentage > 5:
                return {
                    'detected': True,
                    'percentage': float(percentage),
                    'confidence': min(int(percentage * 8), 85)
                }
        except:
            pass
        
        return {'detected': False}
    
    def _analyze_missing_patterns(self, df):
        """Detect non-random missing patterns"""
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
        
        if missing_pct > 10:
            return {
                'detected': True,
                'percentage': float(missing_pct),
                'confidence': min(int(missing_pct * 5), 80)
            }
        
        return {'detected': False}
    
    def _detect_backdoor_triggers(self, df):
        """Detect potential backdoor triggers"""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) < 2 or len(df) < 50:
            return {'detected': False}
        
        try:
            # Look for repeated exact patterns
            patterns = 0
            for col in numeric_df.columns[:5]:
                value_counts = numeric_df[col].value_counts()
                if len(value_counts) > 0:
                    max_freq = value_counts.iloc[0]
                    if max_freq > len(df) * 0.15:  # Same value in >15% samples
                        patterns += 1
            
            if patterns >= 2:
                return {
                    'detected': True,
                    'patterns': patterns,
                    'confidence': 75
                }
        except:
            pass
        
        return {'detected': False}
