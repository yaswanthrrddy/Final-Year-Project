import numpy as np

class RobustnessScorer:
    """Calculate comprehensive robustness score for ML systems"""
    
    def __init__(self):
        self.weights = {
            'adversarial_resistance': 0.35,
            'data_quality': 0.30,
            'model_confidence': 0.20,
            'defense_coverage': 0.15
        }
    
    def calculate_score(self, analysis_results):
        """Calculate overall robustness score"""
        
        scores = {
            'adversarial_resistance': self._score_adversarial(analysis_results),
            'data_quality': self._score_data_quality(analysis_results),
            'model_confidence': self._score_confidence(analysis_results),
            'defense_coverage': self._score_defenses(analysis_results)
        }
        
        # Weighted average
        overall = sum(scores[k] * self.weights[k] for k in scores)
        
        return {
            'overall_score': int(overall),
            'component_scores': scores,
            'risk_level': self._get_risk_level(overall),
            'grade': self._get_grade(overall),
            'recommendations': self._get_recommendations(scores)
        }
    
    def _score_adversarial(self, results):
        """Score adversarial resistance (0-100)"""
        if 'image_analysis' in results:
            adv_risk = results['image_analysis'].get('adversarial_check', {}).get('risk_score', 50)
            return max(0, 100 - adv_risk)
        return 70  # Default moderate score
    
    def _score_data_quality(self, results):
        """Score data quality (0-100)"""
        if 'dataset_analysis' in results:
            risk_score = results['dataset_analysis'].get('overall_risk_score', 50)
            return max(0, 100 - risk_score)
        return 75  # Default good score
    
    def _score_confidence(self, results):
        """Score model confidence (0-100)"""
        if 'image_analysis' in results:
            confidence = results['image_analysis'].get('adversarial_check', {}).get('confidence', 0.7)
            return int(confidence * 100)
        return 80  # Default high confidence
    
    def _score_defenses(self, results):
        """Score defense coverage (0-100)"""
        if 'defenses_applied' in results:
            num_defenses = len(results['defenses_applied'])
            return min(100, num_defenses * 20)  # 20 points per defense
        return 60  # Default moderate coverage
    
    def _get_risk_level(self, score):
        """Determine risk level from score"""
        if score >= 80:
            return 'LOW'
        elif score >= 60:
            return 'MEDIUM'
        elif score >= 40:
            return 'HIGH'
        else:
            return 'CRITICAL'
    
    def _get_grade(self, score):
        """Assign letter grade"""
        if score >= 90:
            return 'A+'
        elif score >= 85:
            return 'A'
        elif score >= 80:
            return 'A-'
        elif score >= 75:
            return 'B+'
        elif score >= 70:
            return 'B'
        elif score >= 65:
            return 'B-'
        elif score >= 60:
            return 'C+'
        elif score >= 55:
            return 'C'
        elif score >= 50:
            return 'C-'
        else:
            return 'F'
    
    def _get_recommendations(self, scores):
        """Generate recommendations based on weak areas"""
        recommendations = []
        
        if scores['adversarial_resistance'] < 70:
            recommendations.append("Implement adversarial training to improve resistance")
        
        if scores['data_quality'] < 70:
            recommendations.append("Clean dataset - remove outliers and poisoned samples")
        
        if scores['model_confidence'] < 70:
            recommendations.append("Retrain model or use ensemble methods for better confidence")
        
        if scores['defense_coverage'] < 70:
            recommendations.append("Deploy multiple defense layers (preprocessing + detection)")
        
        if not recommendations:
            recommendations.append("System shows good robustness - maintain current practices")
        
        return recommendations
    
    def generate_report(self, score_result):
        """Generate robustness score report"""
        report = []
        report.append("🎯 System Robustness Score\n\n")
        report.append("─" * 60 + "\n\n")
        
        # Overall score
        score = score_result['overall_score']
        grade = score_result['grade']
        risk = score_result['risk_level']
        
        report.append(f"📊 Overall Robustness: {score}/100 (Grade: {grade})\n")
        report.append(f"🚦 Risk Level: {risk}\n\n")
        
        # Component breakdown
        report.append("📈 Component Scores:\n\n")
        components = score_result['component_scores']
        
        report.append(f"1. Adversarial Resistance: {components['adversarial_resistance']:.0f}/100\n")
        report.append(f"   Weight: {self.weights['adversarial_resistance']:.0%}\n\n")
        
        report.append(f"2. Data Quality: {components['data_quality']:.0f}/100\n")
        report.append(f"   Weight: {self.weights['data_quality']:.0%}\n\n")
        
        report.append(f"3. Model Confidence: {components['model_confidence']:.0f}/100\n")
        report.append(f"   Weight: {self.weights['model_confidence']:.0%}\n\n")
        
        report.append(f"4. Defense Coverage: {components['defense_coverage']:.0f}/100\n")
        report.append(f"   Weight: {self.weights['defense_coverage']:.0%}\n\n")
        
        report.append("─" * 60 + "\n\n")
        
        # Risk interpretation
        report.append("🔍 Interpretation:\n\n")
        if risk == 'LOW':
            report.append("✅ System demonstrates strong robustness\n")
            report.append("• Well-protected against common attacks\n")
            report.append("• High confidence in predictions\n")
        elif risk == 'MEDIUM':
            report.append("⚠️ System has moderate robustness\n")
            report.append("• Some vulnerabilities present\n")
            report.append("• Improvements recommended\n")
        elif risk == 'HIGH':
            report.append("🔴 System has significant vulnerabilities\n")
            report.append("• Multiple weak points detected\n")
            report.append("• Immediate action required\n")
        else:
            report.append("🚨 CRITICAL: System is highly vulnerable\n")
            report.append("• Severe security risks present\n")
            report.append("• Do not deploy without fixes\n")
        
        report.append("\n💡 Recommendations:\n\n")
        for i, rec in enumerate(score_result['recommendations'], 1):
            report.append(f"{i}. {rec}\n")
        
        return "".join(report)
