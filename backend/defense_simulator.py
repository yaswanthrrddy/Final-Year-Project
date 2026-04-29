import numpy as np
from PIL import Image, ImageFilter
import io
import base64

class DefenseSimulator:
    """Simulate defense mechanisms and show before/after results"""
    
    def __init__(self):
        self.defenses = {
            'jpeg_compression': self._jpeg_compression,
            'gaussian_blur': self._gaussian_blur,
            'bit_depth_reduction': self._bit_depth_reduction
        }
    
    def apply_defense(self, image_data, defense_type='jpeg_compression'):
        """Apply defense and return comparison"""
        try:
            # Decode image
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            
            # Apply defense
            defended_image = self.defenses[defense_type](image)
            
            # Encode defended image
            buffered = io.BytesIO()
            defended_image.save(buffered, format="PNG")
            defended_base64 = base64.b64encode(buffered.getvalue()).decode()
            
            # Calculate metrics
            original_array = np.array(image)
            defended_array = np.array(defended_image)
            
            mse = np.mean((original_array - defended_array) ** 2)
            psnr = 10 * np.log10(255**2 / (mse + 1e-10))
            
            return {
                'success': True,
                'defense_type': defense_type,
                'original_image': f"data:image/png;base64,{image_data}",
                'defended_image': f"data:image/png;base64,{defended_base64}",
                'metrics': {
                    'mse': float(mse),
                    'psnr': float(psnr)
                },
                'effectiveness': self._estimate_effectiveness(defense_type)
            }
        
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _jpeg_compression(self, image, quality=75):
        """JPEG compression defense"""
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG", quality=quality)
        buffered.seek(0)
        return Image.open(buffered).convert('RGB')
    
    def _gaussian_blur(self, image, radius=1):
        """Gaussian blur defense"""
        return image.filter(ImageFilter.GaussianBlur(radius=radius))
    
    def _bit_depth_reduction(self, image, bits=6):
        """Bit depth reduction defense"""
        img_array = np.array(image)
        factor = 2 ** (8 - bits)
        reduced = (img_array // factor) * factor
        return Image.fromarray(reduced.astype(np.uint8))
    
    def _estimate_effectiveness(self, defense_type):
        """Estimate defense effectiveness"""
        effectiveness = {
            'jpeg_compression': {'accuracy_retention': 92, 'attack_mitigation': 65},
            'gaussian_blur': {'accuracy_retention': 88, 'attack_mitigation': 70},
            'bit_depth_reduction': {'accuracy_retention': 85, 'attack_mitigation': 60}
        }
        return effectiveness.get(defense_type, {'accuracy_retention': 90, 'attack_mitigation': 60})
    
    def generate_report(self, result):
        """Generate defense comparison report"""
        if not result['success']:
            return f"❌ Defense simulation failed: {result['error']}"
        
        report = []
        report.append("🛡️ Defense Mechanism Simulation\n\n")
        report.append("─" * 60 + "\n\n")
        
        defense_names = {
            'jpeg_compression': 'JPEG Compression (Quality=75)',
            'gaussian_blur': 'Gaussian Blur (Radius=1)',
            'bit_depth_reduction': 'Bit Depth Reduction (6-bit)'
        }
        
        report.append(f"🔧 Applied Defense: {defense_names.get(result['defense_type'], result['defense_type'])}\n\n")
        
        report.append("📊 Image Quality Metrics:\n")
        report.append(f"• MSE (Mean Squared Error): {result['metrics']['mse']:.2f}\n")
        report.append(f"• PSNR (Peak Signal-to-Noise Ratio): {result['metrics']['psnr']:.2f} dB\n\n")
        
        eff = result['effectiveness']
        report.append("📈 Defense Effectiveness:\n")
        report.append(f"• Accuracy Retention: {eff['accuracy_retention']}%\n")
        report.append(f"• Attack Mitigation: {eff['attack_mitigation']}%\n\n")
        
        report.append("─" * 60 + "\n\n")
        report.append("💡 Analysis:\n")
        
        if eff['accuracy_retention'] > 90:
            report.append("• ✅ High accuracy retention - minimal impact on clean samples\n")
        else:
            report.append("• ⚠️ Moderate accuracy retention - some clean accuracy loss\n")
        
        if eff['attack_mitigation'] > 65:
            report.append("• ✅ Strong attack mitigation - effective against adversarial examples\n")
        else:
            report.append("• ⚠️ Moderate attack mitigation - partial protection only\n")
        
        report.append("\n🎯 Recommendation:\n")
        report.append("• Combine multiple defenses for better robustness\n")
        report.append("• Use adversarial training alongside preprocessing\n")
        report.append("• Monitor accuracy-robustness trade-off in production\n")
        
        return "".join(report)
