import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
import json

class DatasetAnalyzer:
    def __init__(self):
        self.risk_thresholds = {
            'poisoning': 0.7,
            'imbalance': 0.6,
            'outliers': 0.5,
            'duplicates': 0.4
        }
    
    def analyze_dataset(self, df):
        """Comprehensive dataset security analysis"""
        results = {
            'basic_info': self._get_basic_info(df),
            'risks': self._detect_risks(df),
            'class_distribution': self._analyze_classes(df),
            'outliers': self._detect_outliers(df),
            'duplicates': self._check_duplicates(df),
            'missing_values': self._analyze_missing(df),
            'statistics': self._get_statistics(df)
        }
        
        # Calculate overall risk score
        results['overall_risk'] = self._calculate_risk_score(results['risks'])
        
        return results
    
    def _get_basic_info(self, df):
        return {
            'total_samples': len(df),
            'total_features': len(df.columns),
            'numeric_features': len(df.select_dtypes(include=[np.number]).columns),
            'categorical_features': len(df.select_dtypes(include=['object']).columns),
            'memory_usage': f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB"
        }
    
    def _detect_risks(self, df):
        risks = []
        
        # Check for label poisoning indicators
        if len(df.columns) > 0:
            last_col = df.iloc[:, -1]
            if last_col.dtype in ['object', 'int64']:
                class_counts = last_col.value_counts()
                if len(class_counts) > 1:
                    ratio = class_counts.min() / class_counts.max()
                    if ratio < 0.1:
                        risks.append({
                            'type': 'Class Imbalance',
                            'severity': 'HIGH',
                            'score': 85,
                            'description': f'Severe class imbalance detected (ratio: {ratio:.3f})'
                        })
        
        # Check for duplicate samples (potential poisoning)
        dup_ratio = df.duplicated().sum() / len(df)
        if dup_ratio > 0.05:
            risks.append({
                'type': 'Duplicate Samples',
                'severity': 'MEDIUM',
                'score': 60,
                'description': f'{dup_ratio*100:.1f}% duplicate samples found'
            })
        
        # Check for missing values
        missing_ratio = df.isnull().sum().sum() / (len(df) * len(df.columns))
        if missing_ratio > 0.1:
            risks.append({
                'type': 'Missing Data',
                'severity': 'MEDIUM',
                'score': 55,
                'description': f'{missing_ratio*100:.1f}% missing values'
            })
        
        # Check for outliers in numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        outlier_count = 0
        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = ((df[col] < (Q1 - 1.5 * IQR)) | (df[col] > (Q3 + 1.5 * IQR))).sum()
            outlier_count += outliers
        
        outlier_ratio = outlier_count / (len(df) * len(numeric_cols)) if len(numeric_cols) > 0 else 0
        if outlier_ratio > 0.05:
            risks.append({
                'type': 'Outliers Detected',
                'severity': 'MEDIUM',
                'score': 50,
                'description': f'{outlier_ratio*100:.1f}% outlier values detected'
            })
        
        if not risks:
            risks.append({
                'type': 'No Major Risks',
                'severity': 'LOW',
                'score': 10,
                'description': 'Dataset appears clean'
            })
        
        return risks
    
    def _analyze_classes(self, df):
        if len(df.columns) == 0:
            return {}
        
        last_col = df.iloc[:, -1]
        if last_col.dtype in ['object', 'int64']:
            return last_col.value_counts().to_dict()
        return {}
    
    def _detect_outliers(self, df):
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        outliers = {}
        
        for col in numeric_cols[:5]:  # Limit to first 5 numeric columns
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            outlier_mask = (df[col] < (Q1 - 1.5 * IQR)) | (df[col] > (Q3 + 1.5 * IQR))
            outliers[col] = int(outlier_mask.sum())
        
        return outliers
    
    def _check_duplicates(self, df):
        return {
            'total_duplicates': int(df.duplicated().sum()),
            'percentage': round(df.duplicated().sum() / len(df) * 100, 2)
        }
    
    def _analyze_missing(self, df):
        missing = df.isnull().sum()
        return {col: int(count) for col, count in missing.items() if count > 0}
    
    def _get_statistics(self, df):
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) == 0:
            return {}
        
        stats = numeric_df.describe().to_dict()
        return {k: {stat: round(v, 2) for stat, v in vals.items()} for k, vals in stats.items()}
    
    def _calculate_risk_score(self, risks):
        if not risks:
            return 0
        
        total_score = sum(risk['score'] for risk in risks)
        return min(total_score, 100)
    
    def generate_charts(self, df, analysis):
        """Generate visualization charts"""
        charts = {}
        
        # 1. Risk Distribution Pie Chart
        charts['risk_pie'] = self._create_risk_pie(analysis['risks'])
        
        # 2. Class Distribution Bar Chart
        if analysis['class_distribution']:
            charts['class_bar'] = self._create_class_bar(analysis['class_distribution'])
        
        # 3. Missing Values Heatmap
        if analysis['missing_values']:
            charts['missing_heatmap'] = self._create_missing_heatmap(df)
        
        # 4. Outlier Detection Box Plot
        charts['outlier_box'] = self._create_outlier_box(df)
        
        # 5. Risk Score Gauge
        charts['risk_gauge'] = self._create_risk_gauge(analysis['overall_risk'])
        
        # 6. Feature Correlation Heatmap
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) > 1:
            charts['correlation'] = self._create_correlation_heatmap(numeric_df)
        
        return charts
    
    def _create_risk_pie(self, risks):
        fig, ax = plt.subplots(figsize=(8, 6))
        labels = [r['type'] for r in risks]
        sizes = [r['score'] for r in risks]
        colors = ['#ff6b6b' if r['severity'] == 'HIGH' else '#ffa500' if r['severity'] == 'MEDIUM' else '#51cf66' for r in risks]
        
        ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.set_title('Risk Distribution', fontsize=14, fontweight='bold')
        
        return self._fig_to_base64(fig)
    
    def _create_class_bar(self, class_dist):
        fig, ax = plt.subplots(figsize=(10, 6))
        classes = list(class_dist.keys())[:10]  # Limit to 10 classes
        counts = [class_dist[c] for c in classes]
        
        bars = ax.bar(range(len(classes)), counts, color='#667eea')
        ax.set_xlabel('Class', fontsize=12)
        ax.set_ylabel('Sample Count', fontsize=12)
        ax.set_title('Class Distribution', fontsize=14, fontweight='bold')
        ax.set_xticks(range(len(classes)))
        ax.set_xticklabels(classes, rotation=45, ha='right')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom')
        
        plt.tight_layout()
        return self._fig_to_base64(fig)
    
    def _create_missing_heatmap(self, df):
        fig, ax = plt.subplots(figsize=(10, 6))
        missing = df.isnull().sum()
        missing = missing[missing > 0][:10]  # Top 10 columns with missing values
        
        if len(missing) > 0:
            ax.barh(range(len(missing)), missing.values, color='#ff6b6b')
            ax.set_yticks(range(len(missing)))
            ax.set_yticklabels(missing.index)
            ax.set_xlabel('Missing Count', fontsize=12)
            ax.set_title('Missing Values by Feature', fontsize=14, fontweight='bold')
            plt.tight_layout()
        
        return self._fig_to_base64(fig)
    
    def _create_outlier_box(self, df):
        numeric_cols = df.select_dtypes(include=[np.number]).columns[:5]
        
        if len(numeric_cols) > 0:
            fig, ax = plt.subplots(figsize=(10, 6))
            df[numeric_cols].boxplot(ax=ax)
            ax.set_title('Outlier Detection (Box Plot)', fontsize=14, fontweight='bold')
            ax.set_ylabel('Value', fontsize=12)
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            return self._fig_to_base64(fig)
        
        return None
    
    def _create_risk_gauge(self, risk_score):
        fig, ax = plt.subplots(figsize=(8, 4), subplot_kw={'projection': 'polar'})
        
        theta = np.linspace(0, np.pi, 100)
        r = np.ones(100)
        
        # Color gradient based on risk
        if risk_score < 30:
            color = '#51cf66'
            label = 'LOW RISK'
        elif risk_score < 60:
            color = '#ffa500'
            label = 'MEDIUM RISK'
        else:
            color = '#ff6b6b'
            label = 'HIGH RISK'
        
        ax.plot(theta, r, color='lightgray', linewidth=20)
        ax.plot(theta[:int(risk_score)], r[:int(risk_score)], color=color, linewidth=20)
        ax.set_ylim(0, 1.5)
        ax.set_yticks([])
        ax.set_xticks([])
        ax.text(np.pi/2, 0.5, f'{risk_score}%\n{label}', ha='center', va='center', 
               fontsize=16, fontweight='bold')
        ax.set_title('Overall Risk Score', fontsize=14, fontweight='bold', pad=20)
        
        return self._fig_to_base64(fig)
    
    def _create_correlation_heatmap(self, numeric_df):
        fig, ax = plt.subplots(figsize=(10, 8))
        corr = numeric_df.corr()
        
        sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                   square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax)
        ax.set_title('Feature Correlation Matrix', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        return self._fig_to_base64(fig)
    
    def _fig_to_base64(self, fig):
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close(fig)
        return f"data:image/png;base64,{img_base64}"
    
    def generate_report_html(self, analysis, charts):
        """Generate downloadable HTML report"""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Dataset Security Analysis Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; }}
        h1 {{ color: #667eea; border-bottom: 3px solid #667eea; padding-bottom: 10px; }}
        h2 {{ color: #333; margin-top: 30px; }}
        .risk-high {{ color: #ff6b6b; font-weight: bold; }}
        .risk-medium {{ color: #ffa500; font-weight: bold; }}
        .risk-low {{ color: #51cf66; font-weight: bold; }}
        .info-box {{ background: #f0f0f0; padding: 15px; border-radius: 5px; margin: 10px 0; }}
        .chart {{ margin: 20px 0; text-align: center; }}
        .chart img {{ max-width: 100%; border: 1px solid #ddd; border-radius: 5px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background: #667eea; color: white; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔒 Dataset Security Analysis Report</h1>
        <p><strong>Generated:</strong> {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        
        <h2>📊 Basic Information</h2>
        <div class="info-box">
            <p><strong>Total Samples:</strong> {analysis['basic_info']['total_samples']}</p>
            <p><strong>Total Features:</strong> {analysis['basic_info']['total_features']}</p>
            <p><strong>Numeric Features:</strong> {analysis['basic_info']['numeric_features']}</p>
            <p><strong>Categorical Features:</strong> {analysis['basic_info']['categorical_features']}</p>
            <p><strong>Memory Usage:</strong> {analysis['basic_info']['memory_usage']}</p>
        </div>
        
        <h2>⚠️ Risk Assessment</h2>
        <div class="info-box">
            <p><strong>Overall Risk Score:</strong> <span class="risk-{'high' if analysis['overall_risk'] > 60 else 'medium' if analysis['overall_risk'] > 30 else 'low'}">{analysis['overall_risk']}%</span></p>
        </div>
        
        <h3>Detected Risks:</h3>
        <table>
            <tr><th>Risk Type</th><th>Severity</th><th>Score</th><th>Description</th></tr>
"""
        
        for risk in analysis['risks']:
            html += f"""
            <tr>
                <td>{risk['type']}</td>
                <td class="risk-{risk['severity'].lower()}">{risk['severity']}</td>
                <td>{risk['score']}</td>
                <td>{risk['description']}</td>
            </tr>
"""
        
        html += """
        </table>
        
        <h2>📈 Visualizations</h2>
"""
        
        for chart_name, chart_data in charts.items():
            if chart_data:
                html += f"""
        <div class="chart">
            <h3>{chart_name.replace('_', ' ').title()}</h3>
            <img src="{chart_data}" alt="{chart_name}">
        </div>
"""
        
        html += """
        <h2>🛡️ Recommendations</h2>
        <ul>
            <li>Remove duplicate samples to prevent data poisoning</li>
            <li>Balance class distribution using SMOTE or undersampling</li>
            <li>Handle missing values with imputation or removal</li>
            <li>Detect and remove outliers using IQR method</li>
            <li>Validate data sources and apply sanitization</li>
            <li>Use adversarial training for robust models</li>
        </ul>
        
        <p style="margin-top: 40px; text-align: center; color: #888;">
            Generated by ShieldML - Deep Learning Security Analysis System
        </p>
    </div>
</body>
</html>
"""
        return html
