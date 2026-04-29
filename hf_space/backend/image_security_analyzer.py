import base64
import io
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions

class ImageSecurityAnalyzer:
    def __init__(self):
        # Load pre-trained model for feature extraction
        self.model = MobileNetV2(weights='imagenet', include_top=True)
        self.feature_extractor = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')
    
    def analyze_image(self, image_data):
        """Comprehensive security analysis of uploaded image"""
        try:
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            
            width, height = image.size
            
            # Run all security checks
            results = {
                'adversarial_check': self._detect_adversarial(image),
                'spam_check': self._detect_spam(image, width, height),
                'malicious_check': self._detect_malicious_content(image),
                'quality_check': self._analyze_quality(image),
                'metadata': {
                    'width': width,
                    'height': height,
                    'format': image.format,
                    'mode': image.mode
                }
            }
            
            # Calculate overall risk
            overall_risk = self._calculate_overall_risk(results)
            results['overall_risk'] = overall_risk
            
            return results
        
        except Exception as e:
            return {'error': f'Analysis failed: {str(e)}'}
    
    def _detect_adversarial(self, image):
        """Detect adversarial perturbations using prediction confidence"""
        try:
            img_array = np.array(image.resize((224, 224)))
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array)
            
            # Get predictions
            predictions = self.model.predict(img_array, verbose=0)
            decoded = decode_predictions(predictions, top=3)[0]
            
            top_confidence = decoded[0][2]
            confidence_gap = decoded[0][2] - decoded[1][2]
            
            risk_score = 0
            indicators = []
            
            # Low confidence suggests adversarial manipulation
            if top_confidence < 0.5:
                risk_score += 40
                indicators.append(f"Low prediction confidence ({top_confidence:.2f})")
            
            # Small confidence gap suggests uncertainty
            if confidence_gap < 0.1:
                risk_score += 30
                indicators.append(f"Small confidence gap ({confidence_gap:.2f})")
            
            # Check for unusual predictions
            predicted_class = decoded[0][1]
            if 'noise' in predicted_class.lower() or 'pattern' in predicted_class.lower():
                risk_score += 20
                indicators.append("Unusual pattern detected")
            
            return {
                'risk_score': min(risk_score, 100),
                'severity': 'HIGH' if risk_score > 60 else 'MEDIUM' if risk_score > 30 else 'LOW',
                'indicators': indicators,
                'top_prediction': decoded[0][1],
                'confidence': float(top_confidence)
            }
        
        except:
            return {'risk_score': 0, 'severity': 'LOW', 'indicators': [], 'confidence': 0}
    
    def _detect_spam(self, image, width, height):
        """Detect spam/advertising characteristics"""
        img_array = np.array(image)
        
        risk_score = 0
        indicators = []
        
        # Check ad dimensions
        ad_sizes = [(728, 90), (300, 250), (468, 60), (160, 600), (336, 280)]
        if (width, height) in ad_sizes:
            risk_score += 35
            indicators.append(f"Common ad size: {width}x{height}")
        
        # Aspect ratio check
        aspect_ratio = width / height
        if aspect_ratio > 4 or aspect_ratio < 0.25:
            risk_score += 25
            indicators.append(f"Unusual aspect ratio: {aspect_ratio:.2f}")
        
        # Color analysis
        brightness = np.mean(img_array)
        if brightness > 200:
            risk_score += 15
            indicators.append(f"Very bright ({brightness:.0f}/255)")
        
        contrast = np.std(img_array)
        if contrast > 75:
            risk_score += 15
            indicators.append(f"High contrast ({contrast:.0f})")
        
        # Check for solid color blocks (common in ads)
        unique_colors = len(np.unique(img_array.reshape(-1, img_array.shape[2]), axis=0))
        total_pixels = width * height
        if unique_colors < total_pixels * 0.01:
            risk_score += 10
            indicators.append("Low color diversity (flat design)")
        
        return {
            'risk_score': min(risk_score, 100),
            'severity': 'HIGH' if risk_score > 60 else 'MEDIUM' if risk_score > 30 else 'LOW',
            'indicators': indicators
        }
    
    def _detect_malicious_content(self, image):
        """Detect potential malicious patterns"""
        img_array = np.array(image)
        
        risk_score = 0
        indicators = []
        
        # Check for steganography indicators
        # LSB analysis - check if least significant bits have unusual patterns
        lsb = img_array & 1
        lsb_entropy = -np.sum(lsb * np.log2(lsb + 1e-10))
        
        if lsb_entropy > 0.9:
            risk_score += 30
            indicators.append("High LSB entropy (possible steganography)")
        
        # Check for unusual pixel patterns
        pixel_variance = np.var(img_array)
        if pixel_variance < 10:
            risk_score += 20
            indicators.append("Very low variance (suspicious uniformity)")
        
        # Check for embedded triggers (backdoor patterns)
        # Look for small repeated patterns
        if img_array.shape[0] > 50 and img_array.shape[1] > 50:
            corner_patch = img_array[:10, :10]
            corner_std = np.std(corner_patch)
            if corner_std < 5:
                risk_score += 25
                indicators.append("Suspicious corner pattern (possible trigger)")
        
        return {
            'risk_score': min(risk_score, 100),
            'severity': 'CRITICAL' if risk_score > 60 else 'HIGH' if risk_score > 30 else 'LOW',
            'indicators': indicators
        }
    
    def _analyze_quality(self, image):
        """Analyze image quality metrics"""
        img_array = np.array(image)
        
        metrics = {
            'brightness': float(np.mean(img_array)),
            'contrast': float(np.std(img_array)),
            'sharpness': float(np.var(np.gradient(img_array.astype(float)))),
            'color_diversity': len(np.unique(img_array.reshape(-1, img_array.shape[2]), axis=0))
        }
        
        return metrics
    
    def _calculate_overall_risk(self, results):
        """Calculate overall security risk score"""
        if 'error' in results:
            return {'score': 0, 'level': 'UNKNOWN'}
        
        total_score = (
            results['adversarial_check']['risk_score'] * 0.4 +
            results['spam_check']['risk_score'] * 0.3 +
            results['malicious_check']['risk_score'] * 0.3
        )
        
        if total_score > 70:
            level = 'CRITICAL'
        elif total_score > 50:
            level = 'HIGH'
        elif total_score > 30:
            level = 'MEDIUM'
        else:
            level = 'LOW'
        
        return {
            'score': int(total_score),
            'level': level
        }
    
    def generate_report(self, analysis):
        """Generate clean security report"""
        if 'error' in analysis:
            return f"🚨 Error: {analysis['error']}"
        
        report_parts = []
        
        # Header
        report_parts.append("🔒 Image Security Analysis Report\n\n")
        report_parts.append(f"Overall Risk: {analysis['overall_risk']['level']} ({analysis['overall_risk']['score']}/100)\n\n")
        report_parts.append("─" * 60 + "\n\n")
        
        # Image info
        meta = analysis['metadata']
        report_parts.append("📊 Image Information:\n")
        report_parts.append(f"• Dimensions: {meta['width']}x{meta['height']} pixels\n")
        report_parts.append(f"• Format: {meta['format']}\n")
        report_parts.append(f"• Color Mode: {meta['mode']}\n\n")
        
        # Adversarial check
        adv = analysis['adversarial_check']
        report_parts.append(f"⚠️ Adversarial Detection: {adv['severity']}\n")
        report_parts.append(f"   Risk Score: {adv['risk_score']}/100\n")
        if adv['indicators']:
            for ind in adv['indicators']:
                report_parts.append(f"   • {ind}\n")
        else:
            report_parts.append("   ✓ No adversarial patterns detected\n")
        report_parts.append("\n")
        
        # Spam check
        spam = analysis['spam_check']
        report_parts.append(f"📧 Spam Detection: {spam['severity']}\n")
        report_parts.append(f"   Risk Score: {spam['risk_score']}/100\n")
        if spam['indicators']:
            for ind in spam['indicators']:
                report_parts.append(f"   • {ind}\n")
        else:
            report_parts.append("   ✓ No spam characteristics\n")
        report_parts.append("\n")
        
        # Malicious content check
        mal = analysis['malicious_check']
        report_parts.append(f"🛡️ Malicious Content: {mal['severity']}\n")
        report_parts.append(f"   Risk Score: {mal['risk_score']}/100\n")
        if mal['indicators']:
            for ind in mal['indicators']:
                report_parts.append(f"   • {ind}\n")
        else:
            report_parts.append("   ✓ No malicious patterns detected\n")
        report_parts.append("\n")
        
        report_parts.append("─" * 60 + "\n\n")
        
        # Recommendations
        report_parts.append("💡 Recommendations:\n\n")
        
        if analysis['overall_risk']['score'] > 70:
            report_parts.append("🚨 CRITICAL: Do not use this image\n")
            report_parts.append("• Image shows multiple security risks\n")
            report_parts.append("• May contain adversarial perturbations or malicious content\n")
            report_parts.append("• Verify source and re-obtain from trusted location\n")
        elif analysis['overall_risk']['score'] > 50:
            report_parts.append("⚠️ HIGH RISK: Use with caution\n")
            report_parts.append("• Apply input validation before using\n")
            report_parts.append("• Consider preprocessing (resize, normalize)\n")
            report_parts.append("• Monitor model behavior with this input\n")
        elif analysis['overall_risk']['score'] > 30:
            report_parts.append("⚡ MEDIUM RISK: Generally safe with precautions\n")
            report_parts.append("• Standard preprocessing recommended\n")
            report_parts.append("• Verify image source if possible\n")
        else:
            report_parts.append("✅ LOW RISK: Image appears safe\n")
            report_parts.append("• No significant security concerns detected\n")
            report_parts.append("• Safe to use with standard preprocessing\n")
        
        return "".join(report_parts)
