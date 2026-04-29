const chatMessages = document.getElementById('chatMessages');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const imageUpload = document.getElementById('imageUpload');
const imagePreview = document.getElementById('imagePreview');

let uploadedImage = null;

// Image upload handler
imageUpload.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = (event) => {
            uploadedImage = event.target.result;
            imagePreview.innerHTML = `
                <img src="${event.target.result}" alt="Preview">
                <p style="margin-top: 8px; color: #888;">Image ready for spam detection</p>
            `;
            imagePreview.classList.add('show');
        };
        reader.readAsDataURL(file);
    }
});

// Send message on Enter
userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

async function sendMessage() {
    const message = userInput.value.trim();
    
    if (!message && !uploadedImage) return;
    
    userInput.disabled = true;
    sendBtn.disabled = true;
    
    // Display user message
    if (message) {
        addMessage(message, 'user');
    }
    
    // Display image if uploaded
    if (uploadedImage) {
        addImageMessage(uploadedImage, 'user');
    }
    
    userInput.value = '';
    
    const loadingId = addLoadingMessage();
    
    try {
        const modelType = sessionStorage.getItem('modelType') || 'general';
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                message: message || 'Analyze this image for spam',
                image: uploadedImage,
                model_type: modelType
            })
        });
        
        const data = await response.json();
        
        removeLoadingMessage(loadingId);
        
        if (response.ok) {
            addMessage(data.response, 'bot');
            const score = calculateSecurityScore(data.response);
            updateSecurityScore(score);
        } else {
            addMessage(`Error: ${data.error || 'Something went wrong'}`, 'bot');
        }
    } catch (error) {
        removeLoadingMessage(loadingId);
        addMessage('Error: Unable to connect to the server.', 'bot');
    } finally {
        userInput.disabled = false;
        sendBtn.disabled = false;
        userInput.focus();
        
        // Clear image
        uploadedImage = null;
        imagePreview.classList.remove('show');
        imagePreview.innerHTML = '';
        imageUpload.value = '';
    }
}

function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'bot' ? '🤖' : '👤';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    if (sender === 'bot') {
        const formattedText = formatBotMessage(text);
        contentDiv.innerHTML = `<strong>ShieldML Security Advisor</strong><div class="report-content">${formattedText}</div>`;
    } else {
        contentDiv.innerHTML = `<p>${escapeHtml(text)}</p>`;
    }
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addImageMessage(imageSrc, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '👤';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = `<img src="${imageSrc}" style="max-width: 300px; border-radius: 8px;">`;
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function formatBotMessage(text) {
    // First decode HTML entities that Flask jsonify creates
    text = text.replace(/&amp;/g, '&')
               .replace(/&lt;/g, '<')
               .replace(/&gt;/g, '>')
               .replace(/&quot;/g, '"')
               .replace(/&#39;/g, "'");
    
    // Convert newlines to HTML
    text = text.replace(/\n\n/g, '<div style="height: 16px;"></div>')
               .replace(/\n/g, '<br>');
    
    return text;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function addLoadingMessage() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    messageDiv.id = 'loading-message';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '🤖';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = '<strong>ShieldML Security Advisor</strong><p>Analyzing... 🔍</p>';
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    return 'loading-message';
}

function removeLoadingMessage(id) {
    const loadingMsg = document.getElementById(id);
    if (loadingMsg) {
        loadingMsg.remove();
    }
}


// Dataset checking functions
function showDatasetForm() {
    document.getElementById('datasetForm').style.display = 'block';
}

function hideDatasetForm() {
    document.getElementById('datasetForm').style.display = 'none';
}

async function checkDataset() {
    const totalSamples = parseInt(document.getElementById('totalSamples').value);
    const numClasses = parseInt(document.getElementById('numClasses').value);
    const featureDims = parseInt(document.getElementById('featureDims').value);
    const datasetType = document.getElementById('datasetType').value;
    
    if (!totalSamples || !numClasses) {
        alert('Please enter at least total samples and number of classes');
        return;
    }
    
    const datasetInfo = {
        total_samples: totalSamples,
        num_classes: numClasses,
        feature_dimensions: featureDims || 0,
        dataset_type: datasetType || 'unknown',
        class_distribution: generateMockDistribution(numClasses, totalSamples)
    };
    
    hideDatasetForm();
    
    addMessage(`Checking dataset: ${totalSamples} samples, ${numClasses} classes`, 'user');
    
    const loadingId = addLoadingMessage();
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                message: 'Dataset security check',
                dataset: datasetInfo
            })
        });
        
        const data = await response.json();
        
        removeLoadingMessage(loadingId);
        
        if (response.ok) {
            addMessage(data.response, 'bot');
            const score = calculateSecurityScore(data.response);
            updateSecurityScore(score);
        } else {
            addMessage(`Error: ${data.error || 'Something went wrong'}`, 'bot');
        }
    } catch (error) {
        removeLoadingMessage(loadingId);
        addMessage('Error: Unable to connect to the server.', 'bot');
    }
    
    // Clear form
    document.getElementById('totalSamples').value = '';
    document.getElementById('numClasses').value = '';
    document.getElementById('featureDims').value = '';
    document.getElementById('datasetType').value = '';
}

function generateMockDistribution(numClasses, totalSamples) {
    // Generate mock class distribution for demo
    const distribution = {};
    let remaining = totalSamples;
    
    for (let i = 0; i < numClasses - 1; i++) {
        const samples = Math.floor(Math.random() * (remaining / (numClasses - i)));
        distribution[`class_${i}`] = samples;
        remaining -= samples;
    }
    distribution[`class_${numClasses - 1}`] = remaining;
    
    return distribution;
}

function switchTab(tab) {
    // Remove active class from all nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    // Add active class to clicked item
    event.target.closest('.nav-item').classList.add('active');
    
    // Handle tab-specific actions
    if (tab === 'chat') {
        document.getElementById('datasetForm').style.display = 'none';
    } else if (tab === 'image') {
        document.getElementById('imageUpload').click();
    } else if (tab === 'dataset') {
        showDatasetForm();
    }
}

function updateModelType() {
    const modelType = document.getElementById('modelType').value;
    sessionStorage.setItem('modelType', modelType);
    console.log('Model type updated:', modelType);
}


// Security Score Update
function updateSecurityScore(score) {
    const scoreFill = document.getElementById('scoreFill');
    const scoreText = document.getElementById('scoreText');
    
    if (scoreFill && scoreText) {
        scoreFill.style.width = score + '%';
        scoreText.textContent = score;
        
        // Change color based on score
        if (score >= 80) {
            scoreFill.style.background = '#51cf66';
        } else if (score >= 50) {
            scoreFill.style.background = '#667eea';
        } else {
            scoreFill.style.background = '#ff6b6b';
        }
    }
}

// Calculate security score from analysis
function calculateSecurityScore(response) {
    let score = 100;
    
    // Deduct points for threats
    const criticalCount = (response.match(/CRITICAL/g) || []).length;
    const highCount = (response.match(/HIGH/g) || []).length;
    const mediumCount = (response.match(/MEDIUM/g) || []).length;
    
    score -= (criticalCount * 25);
    score -= (highCount * 15);
    score -= (mediumCount * 10);
    
    return Math.max(0, Math.min(100, score));
}


// CSV Upload Handler
const csvUpload = document.getElementById('csvUpload');
const csvPreview = document.getElementById('csvPreview');

csvUpload.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    
    csvPreview.innerHTML = `<p>📊 Analyzing ${file.name}...</p>`;
    csvPreview.classList.add('show');
    
    const formData = new FormData();
    formData.append('file', file);
    
    const loadingId = addLoadingMessage();
    
    try {
        const response = await fetch('/api/analyze-dataset', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        removeLoadingMessage(loadingId);
        
        if (response.ok) {
            displayDatasetAnalysis(data);
        } else {
            addMessage(`Error: ${data.error}`, 'bot');
        }
    } catch (error) {
        removeLoadingMessage(loadingId);
        addMessage('Error: Unable to analyze dataset.', 'bot');
    } finally {
        csvPreview.classList.remove('show');
        csvPreview.innerHTML = '';
        csvUpload.value = '';
    }
});

function displayDatasetAnalysis(data) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '🤖';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    let html = `
        <strong>ShieldML ML-Based Dataset Analysis</strong>
        <div class="dataset-analysis">
            <h3>📊 Dataset: ${data.filename}</h3>
            
            <div class="info-section">
                <h4>Dataset Information</h4>
                <p><strong>Total Samples:</strong> ${data.analysis.total_samples}</p>
                <p><strong>Total Features:</strong> ${data.analysis.total_features}</p>
                <p><strong>Training Safety:</strong> <span class="risk-${data.analysis.training_safety.toLowerCase()}">${data.analysis.training_safety}</span></p>
            </div>
            
            <div class="risk-section">
                <h4>⚠️ ML-Based Risk Assessment</h4>
                <p class="risk-score ${getRiskClass(data.analysis.overall_risk_score)}">
                    Overall Risk Score: ${data.analysis.overall_risk_score}%
                </p>
                <ul>
    `;
    
    data.analysis.risks.forEach(risk => {
        html += `<li class="risk-${risk.severity.toLowerCase()}">
            <strong>${risk.type}</strong> (${risk.severity})
            <br>Confidence: ${risk.confidence}%
            <br>${risk.description}
            <br><em>Suggestion: ${risk.suggestion}</em>
        </li>`;
    });
    
    html += `
                </ul>
            </div>
    `;
    
    // Display charts if available
    if (data.charts && Object.keys(data.charts).length > 0) {
        html += `
            <div class="charts-section">
                <h4>📈 Visualizations</h4>
        `;
        
        for (const [chartName, chartData] of Object.entries(data.charts)) {
            if (chartData) {
                html += `
                    <div class="chart-container">
                        <h5>${chartName.replace(/_/g, ' ').toUpperCase()}</h5>
                        <img src="${chartData}" alt="${chartName}" style="max-width: 100%; border-radius: 8px; margin: 10px 0;">
                    </div>
                `;
            }
        }
        
        html += `
            </div>
        `;
    }
    
    html += `
        </div>
    `;
    
    contentDiv.innerHTML = html;
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    // Update security score
    updateSecurityScore(100 - data.analysis.overall_risk_score);
}

function getRiskClass(score) {
    if (score > 60) return 'risk-high';
    if (score > 30) return 'risk-medium';
    return 'risk-low';
}

async function downloadReport() {
    try {
        const response = await fetch('/api/download-report');
        
        if (!response.ok) {
            const error = await response.json();
            alert(error.error || 'Error downloading report');
            return;
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'dataset_security_report.html';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
        // Show success message
        addMessage('✅ Report downloaded successfully!', 'bot');
    } catch (error) {
        alert('Error downloading report: ' + error.message);
    }
}
