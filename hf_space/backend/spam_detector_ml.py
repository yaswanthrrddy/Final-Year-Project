import base64
import io
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

class ImageSpamDetector:
    def __init__(self):
        # Load pre-trained model
        self.model = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')
        
        # Spam heuristics based on features
        self.spam_patterns = {
            'bright_colors': 30,
            'high_contrast': 20,
            'small_size': 25,
            'ad_dimensions': 30
        }
    
    def analyze_image(self, image_data):
        try:
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            
            width, height = image.size
            
            # Extract features using CNN
            img_array = np.array(image.resize((224, 224)))
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array)
            features = self.model.predict(img_array, verbose=0)[0]
            
            # Calculate spam indicators
            spam_score = 0
            indicators = []
            
            # Check dimensions
            if (width, height) in [(728, 90), (300, 250), (468, 60), (160, 600)]:
                spam_score += 30
                indicators.append("Common ad size detected")
            
            # Check aspect ratio
            aspect_ratio = width / height
            if aspect_ratio > 3 or aspect_ratio < 0.3:
                spam_score += 20
                indicators.append("Unusual aspect ratio")
            
            # Color analysis
            img_array_rgb = np.array(image)
            brightness = np.mean(img_array_rgb)
            if brightness > 200:
                spam_score += 15
                indicators.append("Very bright colors (common in ads)")
            
            # Contrast analysis
            contrast = np.std(img_array_rgb)
            if contrast > 70:
                spam_score += 15
                indicators.append("High contrast detected")
            
            # Feature-based detection (using CNN features)
            feature_variance = np.var(features)
            if feature_variance < 0.01:
                spam_score += 10
                indicators.append("Low visual complexity")
            
            # Determine risk
            if spam_score >= 50:
                result = "HIGH SPAM RISK"
                color = "red"
            elif spam_score >= 30:
                result = "MEDIUM SPAM RISK"
                color = "orange"
            else:
                result = "LOW SPAM RISK"
                color = "green"
            
            return {
                'spam_score': min(spam_score, 100),
                'result': result,
                'color': color,
                'indicators': indicators,
                'image_info': {
                    'width': width,
                    'height': height,
                    'format': image.format,
                    'brightness': round(float(brightness), 2),
                    'contrast': round(float(contrast), 2)
                }
            }
        
        except Exception as e:
            return {'error': f'Failed to analyze: {str(e)}'}
    
    def generate_report(self, analysis):
        if 'error' in analysis:
            return f"Error: {analysis['error']}"
        
        report = f"""
## Image Spam Analysis Report (ML-Enhanced)

### Spam Risk Assessment

**Risk Level:** `{analysis['result']}` ({analysis['spam_score']}/100)

---

### Image Information

• **Dimensions:** {analysis['image_info']['width']} x {analysis['image_info']['height']} pixels
• **Format:** {analysis['image_info']['format']}
• **Brightness:** {analysis['image_info']['brightness']}/255
• **Contrast:** {analysis['image_info']['contrast']}

---

### Spam Indicators
"""
        
        if analysis['indicators']:
            for indicator in analysis['indicators']:
                report += f"\n• {indicator}"
        else:
            report += "\n✓ No spam indicators detected"
        
        report += "\n\n---\n\n### Recommendation\n\n"
        
        if analysis['spam_score'] >= 50:
            report += "**High Risk:** Strong spam characteristics detected using ML analysis."
        elif analysis['spam_score'] >= 30:
            report += "**Medium Risk:** Some spam characteristics detected. Verify source."
        else:
            report += "**Low Risk:** Image appears legitimate based on ML analysis."
        
        return report
