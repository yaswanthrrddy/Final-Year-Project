import numpy as np
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
from PIL import Image
import io
import base64

class AdversarialGenerator:
    """Generate FGSM adversarial examples"""
    
    def __init__(self):
        self.model = MobileNetV2(weights='imagenet', include_top=True)
        self.model.trainable = False
    
    def generate_fgsm(self, image_data, epsilon=0.01):
        """Generate FGSM adversarial example"""
        try:
            # Decode image
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            
            # Preprocess
            img_array = np.array(image.resize((224, 224)))
            original_img = img_array.copy()
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array.astype('float32'))
            
            # Get original prediction
            img_tensor = tf.convert_to_tensor(img_array)
            with tf.GradientTape() as tape:
                tape.watch(img_tensor)
                predictions = self.model(img_tensor)
                loss = tf.keras.losses.categorical_crossentropy(
                    predictions, predictions
                )
            
            # Calculate gradient
            gradient = tape.gradient(loss, img_tensor)
            signed_grad = tf.sign(gradient)
            
            # Generate adversarial example
            adversarial = img_tensor + epsilon * signed_grad
            adversarial = tf.clip_by_value(adversarial, -1, 1)
            
            # Get predictions
            original_pred = self.model.predict(img_tensor, verbose=0)
            adversarial_pred = self.model.predict(adversarial, verbose=0)
            
            orig_decoded = decode_predictions(original_pred, top=1)[0][0]
            adv_decoded = decode_predictions(adversarial_pred, top=1)[0][0]
            
            # Convert adversarial to image
            adv_img = adversarial.numpy()[0]
            adv_img = ((adv_img + 1) * 127.5).astype(np.uint8)
            
            # Encode to base64
            adv_pil = Image.fromarray(adv_img)
            buffered = io.BytesIO()
            adv_pil.save(buffered, format="PNG")
            adv_base64 = base64.b64encode(buffered.getvalue()).decode()
            
            return {
                'success': True,
                'original_image': f"data:image/png;base64,{image_data}",
                'adversarial_image': f"data:image/png;base64,{adv_base64}",
                'original_prediction': {
                    'class': orig_decoded[1],
                    'confidence': float(orig_decoded[2])
                },
                'adversarial_prediction': {
                    'class': adv_decoded[1],
                    'confidence': float(adv_decoded[2])
                },
                'epsilon': epsilon,
                'attack_success': orig_decoded[1] != adv_decoded[1],
                'confidence_drop': float(orig_decoded[2] - adv_decoded[2])
            }
        
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def generate_report(self, result):
        """Generate attack report"""
        if not result['success']:
            return f"❌ Attack generation failed: {result['error']}"
        
        report = []
        report.append("⚔️ FGSM Adversarial Attack Generation\n\n")
        report.append("─" * 60 + "\n\n")
        
        report.append("📊 Original Image Analysis:\n")
        report.append(f"• Predicted Class: {result['original_prediction']['class']}\n")
        report.append(f"• Confidence: {result['original_prediction']['confidence']:.2%}\n\n")
        
        report.append("⚠️ Adversarial Image Analysis:\n")
        report.append(f"• Predicted Class: {result['adversarial_prediction']['class']}\n")
        report.append(f"• Confidence: {result['adversarial_prediction']['confidence']:.2%}\n")
        report.append(f"• Epsilon (perturbation): {result['epsilon']}\n\n")
        
        report.append("🎯 Attack Results:\n")
        if result['attack_success']:
            report.append("• Status: ✅ ATTACK SUCCESSFUL\n")
            report.append(f"• Confidence Drop: {result['confidence_drop']:.2%}\n")
            report.append("• Model was fooled by imperceptible perturbations\n\n")
        else:
            report.append("• Status: ❌ ATTACK FAILED\n")
            report.append("• Model maintained correct prediction\n\n")
        
        report.append("─" * 60 + "\n\n")
        report.append("🛡️ Defense Recommendations:\n")
        report.append("• Apply adversarial training with FGSM examples\n")
        report.append("• Use input preprocessing (JPEG compression, bit-depth reduction)\n")
        report.append("• Implement ensemble defenses with multiple models\n")
        report.append("• Add gradient masking or obfuscation techniques\n")
        
        return "".join(report)
