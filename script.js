// AWS Deployment Referee - Complete Working Script
// This script generates dynamic comparisons without needing a backend API

// Comparison data for all three services
const comparisonData = {
    ec2: {
        name: "Amazon EC2",
        strengths: [
            "Complete control over infrastructure and OS",
            "Consistent performance with dedicated resources",
            "Flexible instance types for specific workloads",
            "Support for legacy applications and custom configurations"
        ],
        limitations: [
            "Requires manual scaling configuration",
            "Ongoing server maintenance responsibility",
            "Pay for capacity whether used or not",
            "Higher operational overhead"
        ],
        cost: {
            low: "Trade-off: Can be expensive with low traffic due to paying for idle capacity",
            medium: "Best fit when traffic is steady - offers predictable pricing",
            high: "Best fit for sustained high traffic with Reserved Instances providing good value"
        },
        scalability: {
            low: "Trade-off: Manual scaling is acceptable for predictable loads",
            medium: "Best fit when Auto Scaling Groups can handle moderate changes",
            high: "Best fit when you can configure scaling effectively for high demands"
        },
        maintenance: {
            minimal: "Trade-off: requires OS updates, patches, monitoring",
            moderate: "Manageable with proper automation and tooling",
            "full-control": "Best fit when you need complete infrastructure control"
        }
    },
    lambda: {
        name: "AWS Lambda",
        strengths: [
            "Zero server management required",
            "Automatic scaling from zero to thousands",
            "Pay only for actual execution time",
            "Ideal for event-driven architectures"
        ],
        limitations: [
            "15-minute maximum execution time",
            "Cold start latency for infrequent functions",
            "Limited to supported runtimes",
            "Complexity with large applications"
        ],
        cost: {
            low: "Best fit when traffic is sporadic - extremely cost-effective pay-per-invocation model",
            medium: "Best fit for variable traffic patterns",
            high: "Trade-off: Can become expensive with constant high traffic"
        },
        scalability: {
            low: "Trade-off: May be over-engineered for minimal scaling needs",
            medium: "Best fit for moderate burst traffic patterns",
            high: "Best fit when you need automatic scaling to handle massive spikes"
        },
        maintenance: {
            minimal: "Best fit when you want AWS to manage all infrastructure",
            moderate: "Trade-off: minimal operational overhead",
            "full-control": "Trade-off: less control over underlying infrastructure"
        }
    },
    ecs: {
        name: "Amazon ECS",
        strengths: [
            "Container orchestration without managing control plane",
            "Good balance of control and managed services",
            "Integrates well with AWS ecosystem",
            "Flexible deployment options (EC2 or Fargate)"
        ],
        limitations: [
            "Container learning curve required",
            "More complex than serverless options",
            "Still requires some infrastructure decisions",
            "Can be more expensive than EC2 for simple workloads"
        ],
        cost: {
            low: "Trade-off: Fargate has minimum costs even at low usage",
            medium: "Best fit with balanced pricing and efficient resource usage",
            high: "Best fit for containerized microservices at scale"
        },
        scalability: {
            low: "Trade-off: May be over-engineered for static workloads",
            medium: "Best fit for container-based applications",
            high: "Best fit with auto-scaling and service discovery for high-scale microservices"
        },
        maintenance: {
            minimal: "Fargate mode minimizes ops work significantly",
            moderate: "Trade-off: containers simplify deployment but require management",
            "full-control": "Good control with ECS on EC2 mode"
        }
    }
};

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeApp);
} else {
    initializeApp();
}

function initializeApp() {
    console.log('🚀 AWS Deployment Referee initialized');
    
    const form = document.getElementById('comparisonForm');
    if (!form) {
        console.error('❌ Form not found');
        return;
    }
    
    // Form submission
    form.addEventListener('submit', handleFormSubmit);
    
    // Real-time validation
    document.querySelectorAll('select').forEach(select => {
        select.addEventListener('change', function() {
            if (this.value) {
                this.classList.remove('error');
                this.classList.add('success');
                const errorEl = document.getElementById(this.id + '-error');
                if (errorEl) errorEl.textContent = '';
            }
        });
    });
    
    console.log('✅ Event listeners attached');
}

async function handleFormSubmit(e) {
    e.preventDefault();
    console.log('📝 Form submitted');
    alert('🔄 Generating comparison... Please wait!');
    
    clearErrors();
    
    const inputs = {
        appType: document.getElementById('appType').value,
        traffic: document.getElementById('traffic').value,
        budget: document.getElementById('budget').value,
        scalability: document.getElementById('scalability').value,
        maintenance: document.getElementById('maintenance').value
    };
    
    console.log('Input values:', inputs);
    
    if (!validateForm(inputs)) {
        console.log('❌ Validation failed');
        alert('❌ Please fill all fields!');
        return;
    }
    
    console.log('✅ Validation passed - calling backend API...');
    showLoading();
    
    try {
        console.log('🌐 Fetching from: http://localhost:5000/api/compare');
        
        // Call backend API
        const response = await fetch('http://localhost:5000/api/compare', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(inputs)
        });
        
        console.log('📥 Response received, status:', response.status);
        
        if (!response.ok) {
            throw new Error(`Backend returned error ${response.status}. Is the backend running? Run: python app.py`);
        }
        
        const result = await response.json();
        console.log('✅ API Response received:', result);
        
        if (result.success) {
            alert('✅ Comparison generated! Scroll down to see results.');
            displayAIComparison(result.data);
            hideLoading();
            showResults();
            showSuccessMessage();
        } else {
            throw new Error(result.error || 'Unknown error');
        }
        
    } catch (error) {
        console.error('❌ Error:', error);
        alert('❌ ERROR: ' + error.message + '\n\nMake sure the backend is running! Check console (F12) for details.');
        hideLoading();
        showError(`Failed to generate comparison: ${error.message}`);
    }
}

function validateForm(inputs) {
    let isValid = true;
    const errors = [];
    
    for (let key in inputs) {
        const field = document.getElementById(key);
        const errorSpan = document.getElementById(key + '-error');
        
        if (!inputs[key]) {
            isValid = false;
            if (field) field.classList.add('error');
            if (errorSpan) errorSpan.textContent = 'Required';
            errors.push(key + ' is required');
        } else {
            if (field) {
                field.classList.remove('error');
                field.classList.add('success');
            }
            if (errorSpan) errorSpan.textContent = '';
        }
    }
    
    if (!isValid) {
        const formErrors = document.getElementById('form-errors');
        if (formErrors) {
            formErrors.innerHTML = '<strong>⚠️ Please complete all required fields</strong>';
            formErrors.classList.add('show');
            formErrors.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
    }
    
    return isValid;
}

function clearErrors() {
    document.querySelectorAll('.error-message').forEach(el => el.textContent = '');
    document.querySelectorAll('select').forEach(el => el.classList.remove('error'));
    const formErrors = document.getElementById('form-errors');
    if (formErrors) {
        formErrors.classList.remove('show');
        formErrors.innerHTML = '';
    }
}

function showLoading() {
    const submitBtn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const btnLoader = document.getElementById('btnLoader');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const resultsSection = document.getElementById('results');
    
    if (submitBtn) submitBtn.disabled = true;
    if (btnText) btnText.textContent = 'Analyzing...';
    if (btnLoader) btnLoader.style.display = 'inline-block';
    if (resultsSection) resultsSection.style.display = 'none';
    if (loadingIndicator) {
        loadingIndicator.style.display = 'block';
        loadingIndicator.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
}

function hideLoading() {
    const submitBtn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const btnLoader = document.getElementById('btnLoader');
    const loadingIndicator = document.getElementById('loadingIndicator');
    
    if (submitBtn) submitBtn.disabled = false;
    if (btnText) btnText.textContent = '🎯 Generate Comparison';
    if (btnLoader) btnLoader.style.display = 'none';
    if (loadingIndicator) loadingIndicator.style.display = 'none';
}

function showResults() {
    const resultsSection = document.getElementById('results');
    if (resultsSection) {
        resultsSection.style.display = 'block';
        setTimeout(() => {
            resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 100);
    }
}

function showSuccessMessage() {
    const resultsSection = document.getElementById('results');
    if (!resultsSection) return;
    
    const firstCard = resultsSection.querySelector('.card');
    if (!firstCard) return;
    
    const successBanner = document.createElement('div');
    successBanner.className = 'success-banner';
    successBanner.innerHTML = '✅ <strong>Comparison Generated!</strong> Review your personalized analysis below.';
    successBanner.style.cssText = 'background: #d4edda; border: 2px solid #28a745; color: #155724; padding: 15px; border-radius: 8px; margin-bottom: 20px; font-weight: 500; animation: fadeIn 0.3s;';
    
    resultsSection.insertBefore(successBanner, firstCard);
    
    setTimeout(() => {
        successBanner.style.transition = 'opacity 0.5s';
        successBanner.style.opacity = '0';
        setTimeout(() => successBanner.remove(), 500);
    }, 4000);
}

// MAIN COMPARISON GENERATION
function generateComparison(inputs) {
    console.log('🔄 Generating comparison sections...');
    generateSummary(inputs);
    generateDetailedAnalysis(inputs);
    generateTradeoffTable(inputs);
    generateBestFitScenarios(inputs);
}

function generateSummary(inputs) {
    const summaryEl = document.getElementById('summary');
    if (!summaryEl) return;
    
    let summary = 'Based on your requirements for a ' + getAppTypeText(inputs.appType) + ' with ' + inputs.traffic + ' traffic, each option presents distinct trade-offs. ';
    
    if (inputs.maintenance === 'minimal') {
        summary += 'Lambda offers the least operational overhead, while ECS with Fargate provides container benefits with managed infrastructure. EC2 gives maximum control but requires ongoing maintenance. ';
    } else if (inputs.maintenance === 'full-control') {
        summary += 'EC2 provides complete infrastructure control, ECS offers container orchestration flexibility, and Lambda handles infrastructure automatically. ';
    } else {
        summary += 'Each service balances control and operational burden differently. ';
    }
    
    if (inputs.budget === 'low-cost') {
        if (inputs.traffic === 'low') {
            summary += "The best fit depends on your usage pattern: Lambda's pay-per-execution works well for sporadic usage, while EC2 and ECS have different cost structures.";
        } else {
            summary += 'The best fit depends on your usage: EC2 Reserved Instances and ECS may offer better value for sustained traffic, while Lambda has different cost characteristics.';
        }
    } else if (inputs.budget === 'performance') {
        summary += 'The best fit depends on your priority: EC2 offers consistent resources, ECS provides container efficiency, and Lambda scales instantly with some cold start trade-offs.';
    } else {
        summary += 'All three services can meet your needs with different cost and performance characteristics.';
    }
    
    summaryEl.textContent = summary;
    console.log('✅ Summary generated');
}

function generateDetailedAnalysis(inputs) {
    ['ec2', 'lambda', 'ecs'].forEach(service => {
        const data = comparisonData[service];
        const container = document.getElementById(service + '-analysis');
        if (!container) return;
        
        let html = '<div class="section"><h4>✅ Strengths</h4><ul>';
        data.strengths.forEach(s => {
            html += '<li>' + s + '</li>';
        });
        html += '</ul></div>';
        
        html += '<div class="section"><h4>⚠️ Limitations</h4><ul>';
        data.limitations.forEach(l => {
            html += '<li>' + l + '</li>';
        });
        html += '</ul></div>';
        
        html += '<div class="section"><h4>💰 Cost</h4><p>' + data.cost[inputs.traffic] + '</p></div>';
        html += '<div class="section"><h4>📈 Scalability</h4><p>' + data.scalability[inputs.scalability] + '</p></div>';
        html += '<div class="section"><h4>🔧 Maintenance</h4><p>' + data.maintenance[inputs.maintenance] + '</p></div>';
        
        container.innerHTML = html;
    });
    console.log('✅ Detailed analysis generated');
}

function generateTradeoffTable(inputs) {
    const tableBody = document.getElementById('tradeoffBody');
    if (!tableBody) return;
    
    const rows = [
        { feature: 'Pricing Model', ec2: 'Pay for provisioned capacity (hourly/monthly)', lambda: 'Pay per request and execution time', ecs: 'Pay for underlying compute (EC2 or Fargate)' },
        { feature: 'Scaling Approach', ec2: 'Manual or Auto Scaling Groups (minutes to scale)', lambda: 'Automatic and instant (zero to thousands)', ecs: 'Service Auto Scaling (container-level)' },
        { feature: 'Cold Start', ec2: 'None - instances always running', lambda: 'Possible (100ms-5s depending on runtime)', ecs: 'Minimal with maintained task count' },
        { feature: 'Execution Time', ec2: 'Unlimited', lambda: 'Maximum 15 minutes per invocation', ecs: 'Unlimited (long-running containers)' },
        { feature: 'Infrastructure Control', ec2: 'Full (OS, networking, storage)', lambda: 'None - fully managed by AWS', ecs: 'Moderate (container configuration)' },
        { feature: 'Maintenance Effort', ec2: 'High (OS patches, security, monitoring)', lambda: 'Minimal (code and dependencies only)', ecs: 'Medium (container and task management)' },
        { feature: 'Traffic Pattern Fit', ec2: getTrafficFit('ec2', inputs.traffic), lambda: getTrafficFit('lambda', inputs.traffic), ecs: getTrafficFit('ecs', inputs.traffic) }
    ];
    
    let html = '';
    rows.forEach(row => {
        html += '<tr><td><strong>' + row.feature + '</strong></td><td>' + row.ec2 + '</td><td>' + row.lambda + '</td><td>' + row.ecs + '</td></tr>';
    });
    
    tableBody.innerHTML = html;
    console.log('✅ Trade-off table generated');
}

function generateBestFitScenarios(inputs) {
    const container = document.getElementById('bestFit');
    if (!container) return;
    
    const scenarios = [
        { 
            title: 'EC2 is a fit when you need:', 
            points: [
                'Complete control over the infrastructure and operating system',
                'Consistent, predictable performance for steady workloads',
                'Legacy applications or specific software dependencies',
                'Long-running processes or sustained high traffic patterns',
                'Custom networking, security, or compliance configurations'
            ]
        },
        { 
            title: 'Lambda is a fit when you need:', 
            points: [
                'Event-driven or scheduled workloads with variable demand',
                'Sporadic or unpredictable traffic patterns',
                'Rapid automatic scaling from zero to high volume',
                'Minimal operational overhead and infrastructure management',
                'Short-duration tasks under 15 minutes'
            ]
        },
        { 
            title: 'ECS is a fit when you need:', 
            points: [
                'Container-based microservices architecture',
                'Balance between infrastructure control and managed services',
                'Application portability across different environments',
                'Deep integration with AWS services and tooling',
                'Flexible deployment (EC2 for control, Fargate for simplicity)'
            ]
        }
    ];
    
    let html = '';
    scenarios.forEach(scenario => {
        html += '<div class="scenario-card"><h3>' + scenario.title + '</h3><ul>';
        scenario.points.forEach(point => {
            html += '<li>' + point + '</li>';
        });
        html += '</ul></div>';
    });
    
    container.innerHTML = html;
    console.log('✅ Fit scenarios generated');
}

// Helper functions
function getAppTypeText(type) {
    const types = {
        'ec2': 'workload requiring full control',
        'lambda': 'event-driven workload',
        'ecs': 'containerized application'
    };
    return types[type] || 'application';
}

function getTrafficFit(service, traffic) {
    const fits = {
        ec2: {
            low: 'Trade-off: Over-provisioned and costly for low traffic',
            medium: 'Best fit: Steady medium traffic with predictable costs',
            high: 'Best fit: Sustained high traffic with Reserved Instances'
        },
        lambda: {
            low: 'Best fit: Sporadic low traffic with pay-per-use pricing',
            medium: 'Best fit: Variable medium traffic with automatic scaling',
            high: 'Trade-off: Can be expensive with constant high volume'
        },
        ecs: {
            low: 'Trade-off: May be over-engineered for minimal traffic',
            medium: 'Best fit: Containerized apps with medium traffic',
            high: 'Best fit: High-scale microservices with auto-scaling'
        }
    };
    return fits[service][traffic] || 'Depends on specific requirements';
}

// Display AI-generated comparison from backend
function displayAIComparison(data) {
    console.log('🎨 Displaying AI-generated comparison');
    
    // Display summary with enhanced styling
    const summaryEl = document.getElementById('summary');
    if (summaryEl && data.summary) {
        summaryEl.innerHTML = '<strong>📋 Overview:</strong> ' + data.summary;
        summaryEl.style.fontSize = '1.1rem';
        summaryEl.style.lineHeight = '1.8';
    }
    
    // Display detailed analysis for each service with enhanced formatting
    ['ec2', 'lambda', 'ecs'].forEach(service => {
        const serviceData = data[service];
        if (!serviceData) return;
        
        const container = document.getElementById(service + '-analysis');
        if (!container) return;
        
        let html = '';
        
        // Strengths section with better styling
        if (serviceData.strengths && serviceData.strengths.length > 0) {
            html += '<div class="analysis-section strengths-section">';
            html += '<h4 class="section-title success">✅ Key Strengths</h4>';
            html += '<ul class="analysis-list">';
            serviceData.strengths.forEach(s => {
                html += '<li class="strength-item">✓ ' + s + '</li>';
            });
            html += '</ul></div>';
        }
        
        // Limitations section with warning styling
        if (serviceData.limitations && serviceData.limitations.length > 0) {
            html += '<div class="analysis-section limitations-section">';
            html += '<h4 class="section-title warning">⚠️ Key Limitations</h4>';
            html += '<ul class="analysis-list">';
            serviceData.limitations.forEach(l => {
                html += '<li class="limitation-item">⚡ ' + l + '</li>';
            });
            html += '</ul></div>';
        }
        
        // Cost consideration with icon
        if (serviceData.cost) {
            html += '<div class="analysis-section cost-section">';
            html += '<h4 class="section-title">💰 Cost Analysis</h4>';
            html += '<p class="analysis-text">' + serviceData.cost + '</p>';
            html += '</div>';
        }
        
        // Scalability with icon
        if (serviceData.scalability) {
            html += '<div class="analysis-section scalability-section">';
            html += '<h4 class="section-title">📈 Scalability</h4>';
            html += '<p class="analysis-text">' + serviceData.scalability + '</p>';
            html += '</div>';
        }
        
        // Maintenance with icon
        if (serviceData.maintenance) {
            html += '<div class="analysis-section maintenance-section">';
            html += '<h4 class="section-title">🔧 Maintenance</h4>';
            html += '<p class="analysis-text">' + serviceData.maintenance + '</p>';
            html += '</div>';
        }
        
        container.innerHTML = html;
    });
    
    // Display trade-off table with enhanced styling
    const tableBody = document.getElementById('tradeoffBody');
    if (tableBody && data.tradeoffs && data.tradeoffs.length > 0) {
        let html = '';
        data.tradeoffs.forEach((row, index) => {
            html += '<tr class="' + (index % 2 === 0 ? 'even-row' : 'odd-row') + '">';
            html += '<td class="feature-cell"><strong>' + (row.feature || '') + '</strong></td>';
            html += '<td class="service-cell ec2-cell">' + (row.ec2 || '') + '</td>';
            html += '<td class="service-cell lambda-cell">' + (row.lambda || '') + '</td>';
            html += '<td class="service-cell ecs-cell">' + (row.ecs || '') + '</td>';
            html += '</tr>';
        });
        tableBody.innerHTML = html;
    }
    
    // Display best-fit scenarios with card styling
    const bestFitContainer = document.getElementById('bestFit');
    if (bestFitContainer && data.bestFit) {
        let html = '';
        
        const services = [
            { key: 'ec2', title: 'Amazon EC2', icon: '🖥️', color: '#FF9900' },
            { key: 'lambda', title: 'AWS Lambda', icon: '⚡', color: '#FF9900' },
            { key: 'ecs', title: 'Amazon ECS', icon: '🐳', color: '#FF9900' }
        ];
        
        services.forEach(service => {
            const scenarios = data.bestFit[service.key];
            if (scenarios && scenarios.length > 0) {
                html += '<div class="scenario-card" style="border-top: 4px solid ' + service.color + ';">';
                html += '<h3 class="scenario-title">' + service.icon + ' Choose ' + service.title + ' when:</h3>';
                html += '<ul class="scenario-list">';
                scenarios.forEach(scenario => {
                    html += '<li class="scenario-item">→ ' + scenario + '</li>';
                });
                html += '</ul></div>';
            }
        });
        
        bestFitContainer.innerHTML = html;
    }
    
    console.log('✅ AI comparison displayed successfully');
}

// Show error message
function showError(message) {
    const resultsSection = document.getElementById('results');
    if (resultsSection) {
        resultsSection.style.display = 'none';
    }
    
    const formErrors = document.getElementById('form-errors');
    if (formErrors) {
        formErrors.innerHTML = '<strong>❌ Error:</strong> ' + message;
        formErrors.classList.add('show');
        formErrors.style.cssText = 'background: #f8d7da; border: 2px solid #dc3545; color: #721c24; padding: 15px; border-radius: 8px; margin-top: 15px;';
        formErrors.scrollIntoView({ behavior: 'smooth', block: 'center' });
    } else {
        alert('Error: ' + message);
    }
}

console.log('✅ Script fully loaded');
