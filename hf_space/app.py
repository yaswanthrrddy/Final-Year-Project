from flask import Flask, request, jsonify, render_template, session, redirect, url_for, make_response
from flask_cors import CORS
import pandas as pd
import numpy as np
from backend.analysis_engine import SecurityAnalysisEngine
from backend.database import Database
from backend.spam_detector_ml import ImageSpamDetector
from backend.image_security_analyzer import ImageSecurityAnalyzer
from backend.dataset_analyzer import DatasetAnalyzer
from backend.ml_risk_analyzer import MLDatasetRiskAnalyzer
from backend.adversarial_generator import AdversarialGenerator
from backend.defense_simulator import DefenseSimulator
from backend.robustness_scorer import RobustnessScorer
from backend.physical_world_analyzer import PhysicalWorldAnalyzer
from functools import wraps

app = Flask(__name__)
app.secret_key = 'change-this-secret-key-in-production-12345'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = 3600  # 1 hour
CORS(app)

# Initialize components
engine = SecurityAnalysisEngine('backend/knowledge_base.json')
db = Database()
spam_detector = ImageSpamDetector()
image_analyzer = ImageSecurityAnalyzer()
dataset_analyzer = DatasetAnalyzer()
ml_risk_analyzer = MLDatasetRiskAnalyzer()
adversarial_gen = AdversarialGenerator()
defense_sim = DefenseSimulator()
robustness_scorer = RobustnessScorer()
physical_analyzer = PhysicalWorldAnalyzer()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """User signup"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if db.create_user(username, email, password):
            return redirect(url_for('login'))
        else:
            return render_template('signup.html', error='Username or email already exists')
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user_id = db.verify_user(username, password)
        if user_id:
            session['user_id'] = user_id
            user_data = db.get_user_by_id(user_id)
            session['username'] = user_data[0]
            return redirect(url_for('ui'))
        else:
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/')
def landing():
    """Serve landing page"""
    return render_template('landing.html')

@app.route('/ui')
@login_required
def ui():
    """Serve the chat interface at /ui endpoint"""
    return render_template('index.html', username=session.get('username'))

@app.route('/dashboard')
@login_required
def index():
    """Redirect to /ui"""
    return redirect(url_for('ui'))

@app.route('/api/chat', methods=['POST'])
@login_required
def chat():
    """Process chat messages, images, dataset info, and attack classification"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        image_data = data.get('image')
        model_type = data.get('model_type', 'general')
        
        # Store model type in session
        session['model_type'] = model_type
        
        # Handle image spam detection
        if image_data:
            analysis = image_analyzer.analyze_image(image_data)
            response_text = image_analyzer.generate_report(analysis)
        else:
            # Handle text-based security analysis
            if not user_message:
                return jsonify({'error': 'Empty message'}), 400
            
            if len(user_message) > 1000:
                return jsonify({'error': 'Message too long'}), 400
            
            # Enhanced analysis
            intent = engine.analyze_intent(user_message)
            threats = engine.classify_threats(intent['threats'])
            defenses = engine.recommend_defenses(intent['threats'])
            
            # Generate comprehensive response
            response_text = engine.generate_response(intent, threats, defenses)
            
            # Save threats to history
            for threat in threats:
                db.save_threat(
                    session['user_id'],
                    threat['name'],
                    threat['risk_level'],
                    model_type,
                    intent.get('confidence', 75)
                )
        
        # Save to database
        db.save_chat(session['user_id'], user_message or 'Analysis request', response_text)
        
        return jsonify({
            'response': response_text
        })
    
    except Exception as e:
        return jsonify({'error': f'Internal error: {str(e)}'}), 500

@app.route('/api/knowledge', methods=['GET'])
@login_required
def get_knowledge():
    """Return available attack types and defenses"""
    return jsonify({
        'attacks': list(engine.kb['attack_types'].keys()),
        'defenses': list(engine.kb['defenses'].keys())
    })

@app.route('/api/summary', methods=['GET'])
@login_required
def get_summary():
    """Return attack vs defense summary table"""
    summary = []
    for attack_id, attack_data in engine.kb['attack_types'].items():
        defenses = []
        for defense_id in attack_data['defenses'][:3]:  # Top 3 defenses
            if defense_id in engine.kb['defenses']:
                defense = engine.kb['defenses'][defense_id]
                defenses.append({
                    'name': defense['name'],
                    'complexity': defense['complexity']
                })
        
        summary.append({
            'attack': attack_data['name'],
            'risk': attack_data['risk_level'],
            'defenses': defenses
        })
    
    return jsonify({'summary': summary})



@app.route('/api/threat-history', methods=['GET'])
@login_required
def get_threat_history():
    """Get user's threat history"""
    threats = db.get_threat_history(session['user_id'], limit=10)
    history = []
    for threat in threats:
        history.append({
            'threat_type': threat[0],
            'risk_level': threat[1],
            'model_type': threat[2],
            'confidence': threat[3],
            'timestamp': threat[4]
        })
    return jsonify({'history': history})

@app.route('/api/analyze-dataset', methods=['POST'])
@login_required
def analyze_dataset():
    """Analyze uploaded dataset with risk detection and charts"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Only CSV files allowed'}), 400
        
        # Read CSV with error handling
        import io
        try:
            df = pd.read_csv(
                io.StringIO(file.stream.read().decode('utf-8')),
                on_bad_lines='skip',
                encoding='utf-8',
                sep=None,
                engine='python'
            )
        except Exception as e:
            file.stream.seek(0)
            try:
                df = pd.read_csv(
                    io.StringIO(file.stream.read().decode('latin-1')),
                    on_bad_lines='skip',
                    sep=None,
                    engine='python'
                )
            except Exception as e2:
                return jsonify({'error': f'CSV parsing failed: {str(e2)}'}), 400
        
        if len(df) == 0:
            return jsonify({'error': 'CSV file is empty'}), 400
        
        print(f"DataFrame loaded: {len(df)} rows, {len(df.columns)} columns")
        
        # Perform ML-based analysis
        ml_analysis = ml_risk_analyzer.analyze(df)
        
        print(f"ML Analysis complete: {len(ml_analysis['risks'])} risks found")
        
        # Generate basic charts (simplified)
        charts = {}
        try:
            if len(ml_analysis['risks']) > 0:
                charts = dataset_analyzer.generate_charts(df, {
                    'risks': ml_analysis['risks'],
                    'overall_risk': ml_analysis['overall_risk_score'],
                    'basic_info': {
                        'total_samples': len(df),
                        'total_features': len(df.columns),
                        'numeric_features': len(df.select_dtypes(include=[np.number]).columns),
                        'categorical_features': len(df.select_dtypes(include=['object']).columns),
                        'memory_usage': f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB"
                    },
                    'class_distribution': {},
                    'outliers': {},
                    'duplicates': {},
                    'missing_values': {},
                    'statistics': {}
                })
        except Exception as chart_error:
            print(f"Chart generation error: {str(chart_error)}")
            charts = {}
        
        # Save to session
        session['last_analysis'] = {
            'analysis': ml_analysis,
            'charts': charts,
            'filename': file.filename
        }
        
        return jsonify({
            'analysis': ml_analysis,
            'charts': charts,
            'filename': file.filename
        })
    
    except Exception as e:
        import traceback
        print(f"Error in analyze_dataset: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Analysis error: {str(e)}'}), 500

@app.route('/api/download-report', methods=['GET'])
@login_required
def download_report():
    """Download HTML report of last analysis"""
    try:
        if 'last_analysis' not in session:
            return jsonify({'error': 'No analysis available. Please analyze a dataset first.'}), 400
        
        data = session['last_analysis']
        
        # Convert analysis dict to proper format if needed
        if isinstance(data.get('analysis'), str):
            import json
            data['analysis'] = json.loads(data['analysis'])
        if isinstance(data.get('charts'), str):
            import json
            data['charts'] = json.loads(data['charts'])
        
        html_report = dataset_analyzer.generate_report_html(data['analysis'], data['charts'])
        
        response = make_response(html_report)
        response.headers['Content-Type'] = 'text/html'
        response.headers['Content-Disposition'] = f'attachment; filename=dataset_report_{data.get("filename", "analysis")}.html'
        
        return response
    
    except Exception as e:
        return jsonify({'error': f'Report generation error: {str(e)}'}), 500

@app.route('/api/generate-adversarial', methods=['POST'])
@login_required
def generate_adversarial():
    """Generate FGSM adversarial example"""
    try:
        data = request.get_json()
        image_data = data.get('image')
        epsilon = data.get('epsilon', 0.01)
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        result = adversarial_gen.generate_fgsm(image_data, epsilon)
        
        if result['success']:
            report = adversarial_gen.generate_report(result)
            db.save_chat(session['user_id'], 'Adversarial Attack Generation', report)
            return jsonify({'result': result, 'report': report})
        else:
            return jsonify({'error': result.get('error', 'Generation failed')}), 500
    
    except Exception as e:
        return jsonify({'error': f'Generation error: {str(e)}'}), 500

@app.route('/api/apply-defense', methods=['POST'])
@login_required
def apply_defense():
    """Apply defense mechanism to image"""
    try:
        data = request.get_json()
        image_data = data.get('image')
        defense_type = data.get('defense_type', 'jpeg_compression')
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        result = defense_sim.apply_defense(image_data, defense_type)
        
        if result['success']:
            report = defense_sim.generate_report(result)
            db.save_chat(session['user_id'], f'Defense Simulation: {defense_type}', report)
            return jsonify({'result': result, 'report': report})
        else:
            return jsonify({'error': result.get('error', 'Defense failed')}), 500
    
    except Exception as e:
        return jsonify({'error': f'Defense error: {str(e)}'}), 500

@app.route('/api/robustness-score', methods=['POST'])
@login_required
def calculate_robustness():
    """Calculate system robustness score"""
    try:
        data = request.get_json()
        analysis_results = data.get('analysis_results', {})
        
        score_result = robustness_scorer.calculate_score(analysis_results)
        report = robustness_scorer.generate_report(score_result)
        
        db.save_chat(session['user_id'], 'Robustness Score Calculation', report)
        
        return jsonify({'score': score_result, 'report': report})
    
    except Exception as e:
        return jsonify({'error': f'Scoring error: {str(e)}'}), 500

@app.route('/api/physical-world-analysis', methods=['POST'])
@login_required
def physical_world_analysis():
    """Analyze physical-world attack scenario"""
    try:
        data = request.get_json()
        scenario_id = data.get('scenario_id')
        
        if not scenario_id:
            return jsonify({'error': 'No scenario specified'}), 400
        
        analysis = physical_analyzer.analyze_scenario(scenario_id)
        
        if 'error' not in analysis:
            report = physical_analyzer.generate_report(analysis)
            db.save_chat(session['user_id'], f'Physical-World Analysis: {scenario_id}', report)
            return jsonify({'analysis': analysis, 'report': report})
        else:
            return jsonify({'error': analysis['error']}), 400
    
    except Exception as e:
        return jsonify({'error': f'Analysis error: {str(e)}'}), 500

@app.route('/api/physical-scenarios', methods=['GET'])
@login_required
def get_physical_scenarios():
    """Get list of physical-world attack scenarios"""
    scenarios = physical_analyzer.get_all_scenarios()
    return jsonify({'scenarios': scenarios})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("ShieldML - Deep Learning Security Analysis System")
    print("="*60)
    print("Server starting on port 7860...")
    print("="*60 + "\n")
    app.run(debug=False, host='0.0.0.0', port=7860)
