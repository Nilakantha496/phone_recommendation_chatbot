document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const chatMessages = document.getElementById('chatMessages');
    const preferenceForm = document.getElementById('preferenceForm');
    const resultsContainer = document.getElementById('resultsContainer');
    const recommendations = document.getElementById('recommendations');
    const analysisContainer = document.getElementById('analysisContainer');
    const analysisContent = document.getElementById('analysisContent');
    const findPhonesBtn = document.getElementById('findPhones');
    const startOverBtn = document.getElementById('startOver');
    
    // User preferences object
    const userPreferences = {
        use_case: '',
        budget: '',
        camera_priority: '',
        battery_priority: '',
        performance_priority: '',
        brand_preference: '',
        storage: '',
        display_size: ''
    };
    
    // Option button event listeners
    document.querySelectorAll('.option-btn').forEach(button => {
        button.addEventListener('click', function() {
            const parentSection = this.closest('.form-section');
            const allButtons = parentSection.querySelectorAll('.option-btn');
            
            // Remove selected class from all buttons in this section
            allButtons.forEach(btn => btn.classList.remove('selected'));
            
            // Add selected class to clicked button
            this.classList.add('selected');
            
            // Update user preferences based on data attributes
            if (this.hasAttribute('data-use-case')) {
                userPreferences.use_case = this.getAttribute('data-use-case');
                addMessage(`I'll primarily use my phone for: ${this.textContent}`, 'user');
            }
            
            if (this.hasAttribute('data-budget')) {
                userPreferences.budget = this.getAttribute('data-budget');
                addMessage(`My budget is: ${this.textContent}`, 'user');
            }
            
            if (this.hasAttribute('data-storage')) {
                userPreferences.storage = this.getAttribute('data-storage');
                addMessage(`Storage preference: ${this.textContent}`, 'user');
            }
            
            if (this.hasAttribute('data-display_size')) {
                userPreferences.display_size = this.getAttribute('data-display_size');
                addMessage(`Display size: ${this.textContent}`, 'user');
            }
            
            if (this.hasAttribute('data-brand')) {
                userPreferences.brand_preference = this.getAttribute('data-brand');
                const brandText = this.textContent === 'Any Brand' ? 'No specific brand preference' : this.textContent;
                addMessage(`Brand preference: ${brandText}`, 'user');
            }
        });
    });
    
    // Priority select event listeners
    document.querySelectorAll('.priority-select').forEach(select => {
        select.addEventListener('change', function() {
            const value = this.value;
            
            if (this.id === 'camera') {
                userPreferences.camera_priority = value;
                if (value) {
                    addMessage(`Camera quality is ${value === 'high' ? 'very' : 'somewhat'} important to me`, 'user');
                }
            }
            
            if (this.id === 'battery') {
                userPreferences.battery_priority = value;
                if (value) {
                    addMessage(`Battery life is ${value === 'high' ? 'very' : 'somewhat'} important to me`, 'user');
                }
            }
            
            if (this.id === 'performance') {
                userPreferences.performance_priority = value;
                if (value) {
                    addMessage(`Performance is ${value === 'high' ? 'very' : 'somewhat'} important to me`, 'user');
                }
            }
        });
    });
    
    // Find phones button click handler
    findPhonesBtn.addEventListener('click', function() {
        // Validate that we have at least a use case and budget
        if (!userPreferences.use_case || !userPreferences.budget) {
            addMessage('Please select at least a primary use and budget range to continue.', 'bot');
            return;
        }
        
        addMessage('Finding the perfect phones for you...', 'bot');
        
        // Send request to backend
        fetch('/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(userPreferences)
        })
        .then(response => response.json())
        .then(data => {
            setTimeout(() => {
                displayRecommendations(data);
            }, 1500);
        })
        .catch(error => {
            console.error('Error:', error);
            addMessage('Sorry, there was an error finding recommendations. Please try again.', 'bot');
        });
    });
    
    // Start over button click handler
    startOverBtn.addEventListener('click', function() {
        // Reset user preferences
        Object.keys(userPreferences).forEach(key => {
            userPreferences[key] = '';
        });
        
        // Reset UI
        document.querySelectorAll('.option-btn').forEach(btn => {
            btn.classList.remove('selected');
        });
        
        document.querySelectorAll('.priority-select').forEach(select => {
            select.value = '';
        });
        
        // Clear chat messages except the initial bot message
        const initialMessage = chatMessages.querySelector('.bot-message');
        chatMessages.innerHTML = '';
        chatMessages.appendChild(initialMessage);
        
        // Show preference form and hide results/analysis
        preferenceForm.style.display = 'block';
        resultsContainer.style.display = 'none';
        analysisContainer.style.display = 'none';
        
        // Add new welcome message
        addMessage('Hello again! Let\'s find you another perfect phone. What will you primarily use it for?', 'bot');
    });
    
    // Function to add a message to the chat
    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message fade-in`;
        
        const messageContent = document.createElement('div');
        messageContent.className = 'message-content';
        messageContent.innerHTML = `<p>${text}</p>`;
        
        messageDiv.appendChild(messageContent);
        chatMessages.appendChild(messageDiv);
        
        // Scroll to bottom of chat
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    // Function to display recommendations
    function displayRecommendations(data) {
    // Hide preference form and show results
    preferenceForm.style.display = 'none';
    resultsContainer.style.display = 'block';
    analysisContainer.style.display = 'block';
    
    // Clear previous recommendations
    recommendations.innerHTML = '';
    analysisContent.innerHTML = '';
    
    const phones = data.recommendations;
    const analysis = data.analysis;
    
    if (phones.length === 0) {
        recommendations.innerHTML = `
            <div class="no-results">
                <h3>🤔 No Perfect Match Found</h3>
                <p>We couldn't find phones that match all your criteria perfectly.</p>
                <p>Try relaxing some filters like budget or brand preference.</p>
                <button id="adjustFilters" class="cta-button secondary" style="margin-top: 20px;">
                    Adjust My Filters
                </button>
            </div>
        `;
        
        // Add event listener for adjust filters button
        document.getElementById('adjustFilters').addEventListener('click', function() {
            startOverBtn.click();
        });
        return;
    }
    
    // Create phone cards for each recommendation
    phones.forEach(phone => {
        const phoneCard = createPhoneCard(phone);
        recommendations.appendChild(phoneCard);
    });
    
    // Display analysis insights
    if (analysis && analysis.price_analysis) {
        displayAnalysisInsights(analysis);
    }
    
    // Add comparison chart
    setTimeout(() => {
        showComparisonChart(phones);
    }, 1000);
    
    // Scroll to results
    resultsContainer.scrollIntoView({ behavior: 'smooth' });
}
    // New function to create phone cards with enhanced information
    function createPhoneCard(phone) {
    const phoneCard = document.createElement('div');
    phoneCard.className = 'phone-card fade-in';
    
    const priceDisplay = phone.price_inr || `₹${phone.price?.toLocaleString('en-IN') || 'N/A'}`;
    
    phoneCard.innerHTML = `
        <div class="phone-header">
            <div class="phone-name">${phone.name}</div>
            <div class="phone-brand">${phone.brand} • ${phone.release_year || 2025}</div>
        </div>
        
        <div class="phone-price-indian">
            <span class="price-inr">${priceDisplay}</span>
            <span class="india-launch">🇮🇳 Launched: ${phone.india_launch_date || '2025'}</span>
        </div>
        
        <div class="phone-popularity">
            <div class="popularity-badge">
                <span class="popularity-text">Popularity in India:</span>
                <span class="popularity-score">${phone.popularity_index || 80}/100</span>
            </div>
        </div>
        
        <div class="phone-specs">
            <div class="spec">
                <div class="spec-label">Camera</div>
                <div class="spec-value">${phone.camera_score}/10</div>
                <div class="spec-bar">
                    <div class="spec-fill camera-fill" style="width: ${phone.camera_score * 10}%"></div>
                </div>
            </div>
            <div class="spec">
                <div class="spec-label">Battery</div>
                <div class="spec-value">${phone.battery_score}/10</div>
                <div class="spec-bar">
                    <div class="spec-fill battery-fill" style="width: ${phone.battery_score * 10}%"></div>
                </div>
            </div>
            <div class="spec">
                <div class="spec-label">Performance</div>
                <div class="spec-value">${phone.performance_score}/10</div>
                <div class="spec-bar">
                    <div class="spec-fill performance-fill" style="width: ${phone.performance_score * 10}%"></div>
                </div>
            </div>
        </div>
        
        <div class="phone-details-indian">
            <div class="detail-row">
                <div class="detail-item">
                    <span class="detail-label">📱 Display:</span>
                    <span class="detail-value">${phone.display_size || 6.5}" • ${phone.refresh_rate || 120}Hz</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">💾 Storage:</span>
                    <span class="detail-value">${phone.storage || 128}GB • ${phone.ram || 8}GB RAM</span>
                </div>
            </div>
            <div class="detail-row">
                <div class="detail-item">
                    <span class="detail-label">⚡ Processor:</span>
                    <span class="detail-value">${phone.processor || 'Not Specified'}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">🔋 Battery:</span>
                    <span class="detail-value">${phone.battery_capacity || 5000}mAh • ${phone.charging_speed || 30}W</span>
                </div>
            </div>
        </div>
        
        <div class="best-for-section">
            <div class="best-for-label">🎯 Best For:</div>
            <div class="use-cases">
                ${phone.use_cases ? phone.use_cases.slice(0, 4).map(useCase => 
                    `<span class="use-case-tag">${useCase.replace('_', ' ')}</span>`
                ).join('') : '<span class="use-case-tag">General Use</span>'}
            </div>
        </div>
        
        <div class="buying-advice">
            <div class="best-platform">
                <span class="platform-label">🛒 Best Platform to Buy:</span>
                <span class="platform-value">${phone.best_buy_platform || 'Flipkart/Amazon'}</span>
            </div>
        </div>
        
        <div class="custom-score-indian">
            <div class="score-label">Match Score for India:</div>
            <div class="score-value">${phone.custom_score ? phone.custom_score.toFixed(1) : (phone.overall_score || 8.0).toFixed(1)}/10</div>
        </div>
        
        <div class="buy-links-indian">
            <a href="${phone.buy_links || `https://www.flipkart.com/search?q=${encodeURIComponent(phone.name)}`}" target="_blank" class="buy-btn flipkart">
                🛒 Buy on Flipkart
            </a>
            <a href="${phone.buy_links ? phone.buy_links.replace('flipkart.com', 'amazon.in') : `https://www.amazon.in/s?k=${encodeURIComponent(phone.name)}`}" target="_blank" class="buy-btn amazon">
                🛒 Buy on Amazon
            </a>
            ${phone.brand === 'Samsung' ? `<a href="https://www.samsung.com/in/" target="_blank" class="buy-btn samsung">🏪 Samsung Store</a>` : ''}
            ${phone.brand === 'Apple' ? `<a href="https://www.apple.com/in/" target="_blank" class="buy-btn apple">🏪 Apple Store</a>` : ''}
            ${phone.brand === 'OnePlus' ? `<a href="https://www.oneplus.in/" target="_blank" class="buy-btn oneplus">🏪 OnePlus Store</a>` : ''}
        </div>
    `;
    
    return phoneCard;
}
    
    // New function to display analysis insights
    function displayAnalysisInsights(analysis) {
        analysisContent.innerHTML = `
            <div class="analysis-insights">
                <h3>📊 Market Insights</h3>
                
                <div class="insight-cards">
                    <div class="insight-card">
                        <h4>Price Analysis</h4>
                        <p>Your selections average $${analysis.price_analysis.recommendation_avg_price.toFixed(0)} 
                        vs market average $${analysis.price_analysis.market_avg_price.toFixed(0)}</p>
                        <img src="${analysis.price_analysis.price_chart}" alt="Price Distribution" class="analysis-chart">
                    </div>
                    
                    <div class="insight-card">
                        <h4>Market Position</h4>
                        <p>Your phones belong to ${analysis.market_position.your_segment}</p>
                        <img src="${analysis.market_position.cluster_chart}" alt="Market Segments" class="analysis-chart">
                    </div>
                    
                    <div class="insight-card">
                        <h4>Trend Analysis</h4>
                        <p>${analysis.trend_analysis.trend_message}</p>
                        <img src="${analysis.trend_analysis.trend_chart}" alt="Market Trends" class="analysis-chart">
                    </div>
                </div>
                
                <div class="correlation-insights">
                    <h4>Top Feature Correlations</h4>
                    <div class="correlation-list">
                        ${analysis.feature_correlation.top_correlations.map(corr => `
                            <div class="correlation-item">
                                <span class="correlation-features">${corr.features}</span>
                                <span class="correlation-value ${Math.abs(corr.correlation) > 0.7 ? 'strong' : 'weak'}">
                                    ${corr.correlation}
                                </span>
                            </div>
                        `).join('')}
                    </div>
                    <img src="${analysis.feature_correlation.heatmap}" alt="Feature Correlations" class="analysis-chart full-width">
                </div>
            </div>
        `;
    }
    
    // New function to show comparison chart
    async function showComparisonChart(phones) {
        try {
            const phoneNames = phones.map(p => p.name).join(',');
            const response = await fetch(`/comparison_chart?phones=${encodeURIComponent(phoneNames)}`);
            const data = await response.json();
            
            if (data.chart) {
                const chartContainer = document.createElement('div');
                chartContainer.className = 'comparison-chart';
                chartContainer.innerHTML = `
                    <h3>📈 Side-by-Side Comparison</h3>
                    <img src="${data.chart}" alt="Phone Comparison Chart" class="analysis-chart full-width">
                `;
                analysisContent.appendChild(chartContainer);
            }
        } catch (error) {
            console.error('Error loading comparison chart:', error);
        }
    }
    
    // Add initial welcome message with delay for effect
    setTimeout(() => {
        addMessage('To get started, please tell me how you plan to use your phone by selecting from the options below.', 'bot');
    }, 1000);
});