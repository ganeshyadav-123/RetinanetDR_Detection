/* Detection Page JavaScript */

let selectedFile = null;
let analysisResult = null;
let probabilityChart = null;

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const selectBtn = document.getElementById('selectBtn');
const previewSection = document.getElementById('previewSection');
const previewImage = document.getElementById('previewImage');
const analyzeBtn = document.getElementById('analyzeBtn');
const changeBtn = document.getElementById('changeBtn');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');
const downloadBtn = document.getElementById('downloadBtn');

// Initialize event listeners
if (selectBtn) selectBtn.addEventListener('click', () => fileInput.click());
if (fileInput) fileInput.addEventListener('change', handleFileSelect);
if (uploadArea) setupDragAndDrop();
if (analyzeBtn) analyzeBtn.addEventListener('click', analyzeImage);
if (changeBtn) changeBtn.addEventListener('click', resetToUpload);
if (newAnalysisBtn) newAnalysisBtn.addEventListener('click', resetInterface);
if (downloadBtn) downloadBtn.addEventListener('click', downloadReport);

// Setup drag and drop
function setupDragAndDrop() {
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploadArea.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            // Create a DataTransfer object to set fileInput.files
            const dt = new DataTransfer();
            for (let i = 0; i < files.length; i++) {
                dt.items.add(files[i]);
            }
            fileInput.files = dt.files;
            handleFileSelect();
        }
    });

    uploadArea.addEventListener('click', () => fileInput.click());
}

// Handle file selection
function handleFileSelect(event) {
    let files;
    
    if (event && event.target && event.target.files) {
        files = event.target.files;
    } else if (fileInput && fileInput.files) {
        files = fileInput.files;
    } else {
        showError('No file selected. Please try again.');
        return;
    }

    if (files.length === 0) {
        showError('No file selected. Please try again.');
        return;
    }

    const file = files[0];
    
    // Validate file
    const validTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif', 'image/bmp'];
    if (!validTypes.includes(file.type)) {
        showError('Please select a valid image file (PNG, JPG, JPEG, GIF, BMP)');
        fileInput.value = '';
        return;
    }

    if (file.size > 16 * 1024 * 1024) {
        showError('File size exceeds 16MB limit');
        fileInput.value = '';
        return;
    }

    selectedFile = file;
    
    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        uploadArea.style.display = 'none';
        previewSection.style.display = 'block';
        errorSection.style.display = 'none';
    };
    reader.onerror = () => {
        showError('Failed to read file. Please try again.');
    };
    
    try {
        reader.readAsDataURL(file);
    } catch (e) {
        showError('Error reading file: ' + e.message);
    }
}

// Analyze image
function analyzeImage() {
    if (!selectedFile) {
        showError('No image selected');
        return;
    }

    const formData = new FormData();
    formData.append('file', selectedFile);

    // Show loading state
    previewSection.style.display = 'none';
    loadingSection.style.display = 'block';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';

    // Send request
    fetch('/api/detect', {
        method: 'POST',
        body: formData
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        if (data.success) {
            analysisResult = data;
            displayResults(data);
        } else {
            showError(data.error || 'Analysis failed. Please try again.');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showError('Error during analysis: ' + error.message);
    })
    .finally(() => {
        loadingSection.style.display = 'none';
    });
}

// Display results
function displayResults(result) {
    const classInfo = result.class_info;
    const probabilities = result.probabilities;
    
    // Update classification result
    const resultIconBg = document.getElementById('resultIconBg');
    const resultIcon = document.getElementById('resultIcon');
    const resultClass = document.getElementById('resultClass');
    const resultLabel = document.getElementById('resultLabel');
    const resultDescription = document.getElementById('resultDescription');
    const confidenceBadge = document.getElementById('confidenceBadge');
    
    // Set colors based on severity
    const colorMap = {
        'success': '#198754',
        'info': '#0dcaf0',
        'warning': '#ffc107',
        'danger': '#dc3545'
    };
    
    const bgColor = colorMap[classInfo.color] || '#0d6efd';
    resultIconBg.style.backgroundColor = bgColor;
    resultIconBg.style.color = 'white';
    
    resultIcon.textContent = classInfo.icon;
    resultClass.textContent = classInfo.label;
    resultLabel.textContent = `Severity: ${classInfo.severity}`;
    resultDescription.textContent = classInfo.description;
    
    const confidencePercent = (result.confidence * 100).toFixed(2);
    confidenceBadge.textContent = `${confidencePercent}% Confident`;
    confidenceBadge.className = `badge badge-lg bg-${classInfo.color}`;
    
    // Update probability chart
    displayProbabilityChart(probabilities);
    
    // Update probability details
    displayProbabilityDetails(probabilities);
    
    // Update recommendations
    displayRecommendations(result.prediction, classInfo);
    
    // Show results section
    resultsSection.style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Display probability chart
function displayProbabilityChart(probabilities) {
    const ctx = document.getElementById('probabilityChart');
    
    if (probabilityChart) {
        probabilityChart.destroy();
    }
    
    const labels = ['No DR', 'Mild', 'Moderate', 'Severe', 'PDR'];
    const colors = ['#198754', '#0dcaf0', '#ffc107', '#dc3545', '#8b0000'];
    
    const chartContainer = document.getElementById('probabilityChart');
    const canvas = document.createElement('canvas');
    chartContainer.innerHTML = '';
    chartContainer.appendChild(canvas);
    
    probabilityChart = new Chart(canvas, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Probability',
                data: probabilities.map(p => (p * 100).toFixed(2)),
                backgroundColor: colors,
                borderColor: colors,
                borderWidth: 2,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            indexAxis: 'x',
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: 'Probability (%)'
                    }
                }
            }
        }
    });
}

// Display probability details
function displayProbabilityDetails(probabilities) {
    const labels = ['No DR', 'Mild NPDR', 'Moderate NPDR', 'Severe NPDR', 'PDR'];
    const detailsContainer = document.getElementById('probabilityDetails');
    detailsContainer.innerHTML = '';
    
    probabilities.forEach((prob, idx) => {
        const percentage = (prob * 100).toFixed(2);
        const color = ['success', 'info', 'warning', 'danger', 'danger'][idx];
        
        const html = `
            <div class="col-md-6 col-lg-4">
                <div class="card">
                    <div class="card-body">
                        <h6 class="card-title">${labels[idx]}</h6>
                        <div class="progress mb-2" style="height: 20px;">
                            <div class="progress-bar bg-${color}" style="width: ${percentage}%"></div>
                        </div>
                        <p class="card-text"><strong>${percentage}%</strong></p>
                    </div>
                </div>
            </div>
        `;
        detailsContainer.innerHTML += html;
    });
}

// Display recommendations
function displayRecommendations(prediction, classInfo) {
    const recommendations = {
        0: {
            title: 'No Diabetic Retinopathy Detected',
            points: [
                'Continue regular eye examinations annually',
                'Maintain strict blood sugar control',
                'Manage blood pressure and cholesterol',
                'Follow a healthy lifestyle and diet',
                'No immediate intervention needed'
            ]
        },
        1: {
            title: 'Mild Nonproliferative Diabetic Retinopathy',
            points: [
                'Schedule follow-up examination in 6-12 months',
                'Optimize glycemic control (HbA1c < 7%)',
                'Monitor blood pressure regularly',
                'Consider referral to ophthalmologist if needed',
                'Educate patient about risk factors'
            ]
        },
        2: {
            title: 'Moderate Nonproliferative Diabetic Retinopathy',
            points: [
                'Urgent referral to ophthalmologist recommended',
                'Follow-up examination within 3-6 months',
                'Intensive glycemic and blood pressure control',
                'Assess need for laser treatment',
                'Regular monitoring for macular edema'
            ]
        },
        3: {
            title: 'Severe Nonproliferative Diabetic Retinopathy',
            points: [
                'Immediate referral to retinal specialist',
                'Close monitoring for progression to PDR',
                'Evaluate for anti-VEGF therapy',
                'Aggressive control of blood glucose and BP',
                'Frequent follow-up visits (4-6 weeks)'
            ]
        },
        4: {
            title: 'Proliferative Diabetic Retinopathy - URGENT',
            points: [
                'URGENT specialist referral required',
                'Risk of severe vision loss and blindness',
                'Immediate evaluation for laser treatment',
                'Consider anti-VEGF intravitreal injections',
                'May require vitrectomy surgery',
                'Frequent monitoring and immediate intervention'
            ]
        }
    };

    const rec = recommendations[prediction];
    let html = `<h6 class="alert-heading mb-3">${rec.title}</h6>`;
    html += '<ul class="mb-0">';
    rec.points.forEach(point => {
        html += `<li>${point}</li>`;
    });
    html += '</ul>';
    
    document.getElementById('recommendations').innerHTML = html;
}

// Reset to upload
function resetToUpload() {
    selectedFile = null;
    fileInput.value = '';
    previewSection.style.display = 'none';
    uploadArea.style.display = 'block';
}

// Reset interface
function resetInterface() {
    selectedFile = null;
    analysisResult = null;
    fileInput.value = '';
    previewSection.style.display = 'none';
    uploadArea.style.display = 'block';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
    loadingSection.style.display = 'none';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Show error
function showError(message) {
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    previewSection.style.display = 'none';
    loadingSection.style.display = 'none';
    resultsSection.style.display = 'none';
}

// Download report
function downloadReport() {
    if (!analysisResult) return;
    
    const result = analysisResult;
    const classInfo = result.class_info;
    
    let reportContent = `
DIABETIC RETINOPATHY DETECTION REPORT
======================================

Generated: ${new Date().toLocaleString()}

DETECTION RESULT
----------------
Classification: ${classInfo.label}
Severity Level: ${classInfo.severity}
Confidence Score: ${(result.confidence * 100).toFixed(2)}%

DESCRIPTION
-----------
${classInfo.description}

PROBABILITY DISTRIBUTION
------------------------
`;

    const labels = ['No DR', 'Mild NPDR', 'Moderate NPDR', 'Severe NPDR', 'PDR'];
    result.probabilities.forEach((prob, idx) => {
        reportContent += `${labels[idx]}: ${(prob * 100).toFixed(2)}%\n`;
    });

    reportContent += `
CLINICAL RECOMMENDATIONS
------------------------
`;

    const recommendations = {
        0: ['Continue regular eye examinations annually', 'Maintain strict blood sugar control', 'Manage blood pressure and cholesterol'],
        1: ['Schedule follow-up examination in 6-12 months', 'Optimize glycemic control', 'Monitor blood pressure regularly'],
        2: ['Urgent referral to ophthalmologist recommended', 'Follow-up examination within 3-6 months', 'Intensive glycemic control'],
        3: ['Immediate referral to retinal specialist', 'Close monitoring for progression', 'Evaluate for anti-VEGF therapy'],
        4: ['URGENT specialist referral required', 'Risk of severe vision loss', 'Immediate evaluation for laser treatment']
    };

    recommendations[result.prediction].forEach(rec => {
        reportContent += `• ${rec}\n`;
    });

    reportContent += `
DISCLAIMER
----------
This AI-assisted detection tool is designed to support clinical decision-making.
It should not replace professional medical evaluation by a qualified ophthalmologist.
All findings should be reviewed and confirmed by a licensed eye care professional.
`;

    // Download as text file
    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(reportContent));
    element.setAttribute('download', `DR_Report_${new Date().toISOString().slice(0, 10)}.txt`);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
}
