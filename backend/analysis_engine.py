import json
import re
from typing import Dict, List, Tuple

class SecurityAnalysisEngine:
    def __init__(self, knowledge_base_path: str):
        with open(knowledge_base_path, 'r') as f:
            self.kb = json.load(f)
    
    def analyze_intent(self, user_query: str) -> Dict:
        """Extract intent from user query using keyword matching"""
        query_lower = user_query.lower()
        
        # Detect model type
        model_type = self._detect_model_type(query_lower)
        
        # Detect application domain
        domain = self._detect_domain(query_lower)
        
        # Detect security concerns
        threats = self._detect_threats(query_lower)
        
        # Calculate confidence
        confidence = self._calculate_confidence(query_lower, threats)
        
        return {
            "model_type": model_type,
            "domain": domain,
            "threats": threats,
            "query": user_query,
            "confidence": confidence
        }
    
    def _detect_model_type(self, query: str) -> str:
        """Identify ML model type from query"""
        model_keywords = {
            "cnn": ["cnn", "convolutional", "resnet", "vgg", "image classifier"],
            "rnn": ["rnn", "lstm", "gru", "recurrent"],
            "transformer": ["transformer", "bert", "gpt", "attention", "llm"],
            "gan": ["gan", "generative", "generator", "discriminator"],
            "reinforcement": ["reinforcement", "rl", "q-learning", "policy"]
        }
        
        for model, keywords in model_keywords.items():
            if any(kw in query for kw in keywords):
                return model
        return "general"
    
    def _detect_domain(self, query: str) -> str:
        """Identify application domain"""
        domains = {
            "computer_vision": ["image", "vision", "object detection", "facial", "autonomous vehicle"],
            "nlp": ["text", "nlp", "language", "sentiment", "chatbot"],
            "healthcare": ["medical", "diagnosis", "patient", "healthcare"],
            "finance": ["financial", "fraud", "trading", "banking"],
            "iot": ["iot", "sensor", "embedded", "edge device"]
        }
        
        for domain, keywords in domains.items():
            if any(kw in query for kw in keywords):
                return domain
        return "general"
    
    def _detect_threats(self, query: str) -> List[str]:
        """Identify potential security threats from query"""
        detected = []
        
        for threat_id, threat_data in self.kb["attack_types"].items():
            keywords = threat_data["keywords"]
            scenarios = threat_data["scenarios"]
            
            # Check if any keyword or scenario matches
            if any(kw in query for kw in keywords) or any(sc in query for sc in scenarios):
                detected.append(threat_id)
        
        # If no specific threat detected, infer from context
        if not detected:
            if any(word in query for word in ["secure", "protect", "safe", "vulnerability", "risk"]):
                detected = ["adversarial_attacks", "data_poisoning"]  # Default common threats
        
        return detected
    
    def _calculate_confidence(self, query: str, threats: List[str]) -> int:
        """Calculate confidence score based on keyword matches"""
        if not threats:
            return 50  # Low confidence if no threats detected
        
        total_keywords = 0
        matched_keywords = 0
        
        for threat_id in threats:
            if threat_id in self.kb["attack_types"]:
                keywords = self.kb["attack_types"][threat_id]["keywords"]
                total_keywords += len(keywords)
                matched_keywords += sum(1 for kw in keywords if kw in query)
        
        if total_keywords == 0:
            return 50
        
        confidence = int((matched_keywords / total_keywords) * 100)
        return min(95, max(50, confidence))  # Clamp between 50-95%
    
    def classify_threats(self, threats: List[str]) -> List[Dict]:
        """Get detailed information about identified threats"""
        threat_details = []
        
        for threat_id in threats:
            if threat_id in self.kb["attack_types"]:
                threat = self.kb["attack_types"][threat_id]
                threat_details.append({
                    "id": threat_id,
                    "name": threat["name"],
                    "description": threat["description"],
                    "risk_level": threat["risk_level"],
                    "scenarios": threat["scenarios"]
                })
        
        return threat_details
    
    def recommend_defenses(self, threats: List[str]) -> List[Dict]:
        """Map threats to appropriate defense mechanisms"""
        defense_ids = set()
        
        for threat_id in threats:
            if threat_id in self.kb["attack_types"]:
                threat_defenses = self.kb["attack_types"][threat_id]["defenses"]
                defense_ids.update(threat_defenses)
        
        defenses = []
        for defense_id in defense_ids:
            if defense_id in self.kb["defenses"]:
                defense = self.kb["defenses"][defense_id]
                defenses.append({
                    "id": defense_id,
                    "name": defense["name"],
                    "description": defense["description"],
                    "effectiveness": defense["effectiveness"],
                    "complexity": defense["complexity"]
                })
        
        # Sort by effectiveness
        effectiveness_order = {"high": 3, "medium": 2, "low": 1}
        defenses.sort(key=lambda x: effectiveness_order.get(x["effectiveness"], 0), reverse=True)
        
        return defenses
    
    def generate_response(self, intent: Dict, threats: List[Dict], defenses: List[Dict]) -> str:
        """Generate clean, structured response without markdown symbols"""
        response_parts = []
        
        if not threats:
            return """🔒 ShieldML Security Advisor

I can help you analyze security risks in ML/DL systems.

Ask me about:
• Adversarial attacks on your model
• Data poisoning and backdoor detection
• Privacy attacks (membership inference)
• Model extraction/stealing
• Physical-world attacks
• Defense strategies and implementations

Example: "How to protect my CNN from adversarial attacks?"
"""
        
        # Header
        response_parts.append("🔒 Real-Time Security Analysis\n\n")
        response_parts.append(f"Analysis Time: {self._get_timestamp()}\n")
        response_parts.append(f"Domain: {intent['domain'].replace('_', ' ').title()}\n")
        response_parts.append(f"Model Type: {intent['model_type'].upper()}\n")
        response_parts.append(f"Confidence: {intent.get('confidence', 75)}%\n\n")
        response_parts.append("─" * 60 + "\n\n")
        
        # Threat summary
        critical_count = sum(1 for t in threats if t['risk_level'] == 'critical')
        high_count = sum(1 for t in threats if t['risk_level'] == 'high')
        
        if critical_count > 0:
            response_parts.append(f"🚨 ALERT: {critical_count} CRITICAL threat(s) detected\n\n")
        if high_count > 0:
            response_parts.append(f"⚠️ WARNING: {high_count} HIGH-risk threat(s) detected\n\n")
        
        # Detailed threats
        response_parts.append("⚠️ Detected Threats:\n\n")
        
        for i, threat in enumerate(threats, 1):
            risk_emoji = "🚨" if threat['risk_level'] == 'critical' else "⚠️" if threat['risk_level'] == 'high' else "⚡"
            
            response_parts.append(f"{risk_emoji} {i}. {threat['name']}\n")
            response_parts.append(f"   Risk Level: {threat['risk_level'].upper()}\n")
            response_parts.append(f"   Attack Phase: {threat.get('attack_phase', 'N/A').upper()}\n\n")
            response_parts.append(f"   Description: {threat['description']}\n\n")
            
            if threat.get('real_world_impact'):
                response_parts.append(f"   Real-World Impact: {threat['real_world_impact']}\n\n")
            
            if threat['scenarios']:
                scenarios = ', '.join(threat['scenarios'][:4])
                response_parts.append(f"   Common in: {scenarios}\n\n")
        
        response_parts.append("─" * 60 + "\n\n")
        
        # Defense recommendations
        if defenses:
            response_parts.append("🛡️ Defense Recommendations (Priority Order):\n\n")
            
            for i, defense in enumerate(defenses[:5], 1):
                eff_emoji = "🟢" if defense['effectiveness'] == 'high' else "🟡" if defense['effectiveness'] == 'medium' else "🔴"
                comp_emoji = "⚡" if defense['complexity'] == 'low' else "⚙️" if defense['complexity'] == 'medium' else "🔧"
                
                response_parts.append(f"{i}. {defense['name']} {eff_emoji}\n")
                response_parts.append(f"   Effectiveness: {defense['effectiveness'].capitalize()} | Complexity: {defense['complexity'].capitalize()} {comp_emoji}\n\n")
                response_parts.append(f"   {defense['description']}\n\n")
                
                if defense.get('implementation'):
                    response_parts.append(f"   Implementation: {defense['implementation']}\n\n")
        
        response_parts.append("─" * 60 + "\n\n")
        
        # Action items
        response_parts.append("✅ Immediate Action Items:\n\n")
        
        if critical_count > 0:
            response_parts.append("URGENT (Do Now):\n")
            response_parts.append("• Halt production deployment immediately\n")
            response_parts.append("• Audit training data for poisoning\n")
            response_parts.append("• Implement critical defenses before release\n\n")
        
        response_parts.append("Short-term (1-2 weeks):\n")
        response_parts.append("• Implement top 3 recommended defenses\n")
        response_parts.append("• Set up monitoring and logging\n")
        response_parts.append("• Test model robustness with adversarial examples\n\n")
        
        response_parts.append("Long-term (1-3 months):\n")
        response_parts.append("• Establish security testing pipeline\n")
        response_parts.append("• Regular security audits\n")
        response_parts.append("• Train team on ML security best practices\n\n")
        
        response_parts.append("─" * 60 + "\n\n")
        
        # Additional help
        response_parts.append("📚 Need More Help?\n\n")
        response_parts.append("• Upload CSV dataset for automated risk analysis\n")
        response_parts.append("• Upload images to detect spam/adversarial content\n")
        response_parts.append("• Ask follow-up questions for specific scenarios\n")
        
        return "".join(response_parts)
    
    def _get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
