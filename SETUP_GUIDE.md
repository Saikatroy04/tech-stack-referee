# 🚀 Tech Stack Referee - Setup Guide

## ✅ Connection Complete!

Your frontend and backend are now connected. The form will:
1. Capture user inputs (app type, traffic, budget, scalability, maintenance)
2. Send them to your Flask backend via HTTP POST request
3. Backend calls OpenAI/Claude to generate AI-powered comparison
4. Returns structured comparison text to frontend
5. Frontend displays the results in a beautiful UI

---

## 📋 Prerequisites Setup

### 1. Install Python Dependencies

```bash
# Activate virtual environment (already done based on terminal history)
.venv\Scripts\Activate.ps1

# Install required packages
pip install -r requirements.txt
```

### 2. Configure API Key

You need an OpenAI API key (or Anthropic Claude key):

**Option A: OpenAI (Recommended)**
1. Go to https://platform.openai.com/api-keys
2. Create an account and generate an API key
3. Open `.env` file
4. Replace `your_openai_api_key_here` with your actual key:
   ```
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
   ```

**Option B: Anthropic Claude**
1. Go to https://console.anthropic.com/
2. Create account and get API key
3. Update `.env`:
   ```
   ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx
   ```
4. Update `app.py` line 182 to use Claude instead:
   ```python
   comparison_result = generate_ai_comparison_claude(prompt)
   ```

---

## 🎮 How to Run

### Step 1: Start the Backend (Flask Server)

```bash
# Make sure virtual environment is activated
.venv\Scripts\Activate.ps1

# Run the Flask backend
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 2: Open the Frontend

```bash
# Option 1: Double-click index.html in File Explorer
# OR
# Option 2: Open with Live Server in VS Code
# OR
# Option 3: Use Python's built-in server
python -m http.server 8000
# Then visit: http://localhost:8000
```

### Step 3: Test the Application

1. Open `index.html` in your browser
2. Fill out all form fields:
   - Application Type
   - Expected Traffic
   - Budget Priority
   - Scalability Importance
   - Maintenance Preference
3. Click "🎯 Generate Comparison"
4. Wait 5-10 seconds for AI to generate response
5. View your personalized comparison!

---

## 🔧 Troubleshooting

### Issue: "Failed to fetch" or CORS error

**Solution 1:** Make sure Flask backend is running on `http://localhost:5000`

**Solution 2:** Check if CORS is enabled in `app.py` (already done):
```python
from flask_cors import CORS
CORS(app)
```

**Solution 3:** If using file:// protocol, use a local server instead:
```bash
python -m http.server 8000
```

### Issue: "AI generation failed"

**Check:**
1. Is your API key valid in `.env` file?
2. Do you have OpenAI credits? (Check: https://platform.openai.com/usage)
3. Check Flask terminal for error messages

**Quick Test:**
```bash
# Test if API key works
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', os.getenv('OPENAI_API_KEY')[:10] + '...')"
```

### Issue: API is slow (10+ seconds)

**Normal:** GPT-4 can take 5-15 seconds to generate comprehensive responses

**Speed it up:**
- Use `gpt-3.5-turbo` instead of `gpt-4o` in `app.py` line 179
- Reduce `max_tokens` from 2500 to 1500

---

## 🎯 API Endpoints

### GET `/`
Health check endpoint
```bash
curl http://localhost:5000/
```

### POST `/api/compare`
Generate comparison

**Request:**
```json
{
  "appType": "lambda",
  "traffic": "low",
  "budget": "low-cost",
  "scalability": "high",
  "maintenance": "minimal"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "summary": "...",
    "ec2": { "strengths": [...], "limitations": [...], ... },
    "lambda": { "strengths": [...], "limitations": [...], ... },
    "ecs": { "strengths": [...], "limitations": [...], ... },
    "tradeoffs": [...],
    "bestFit": { "ec2": [...], "lambda": [...], "ecs": [...] }
  }
}
```

---

## 📊 Testing with cURL

```bash
curl -X POST http://localhost:5000/api/compare \
  -H "Content-Type: application/json" \
  -d "{\"appType\":\"lambda\",\"traffic\":\"low\",\"budget\":\"low-cost\",\"scalability\":\"high\",\"maintenance\":\"minimal\"}"
```

---

## 🚀 Next Steps

1. **Test the connection:** Run both backend and frontend, submit a form
2. **Customize AI prompt:** Edit `build_comparison_prompt()` in `app.py`
3. **Style improvements:** Modify `styles.css` for your design
4. **Add features:**
   - Save comparisons to database
   - Export results as PDF
   - Add more AWS services (RDS, S3, etc.)
   - User authentication

---

## 📝 File Structure

```
Tech Stack Referee/
├── index.html          # Frontend UI
├── script.js           # Frontend logic (NOW CONNECTED TO BACKEND!)
├── styles.css          # Styling
├── app.py              # Flask backend (AI integration)
├── requirements.txt    # Python dependencies
├── .env                # API keys (SECRET - don't commit!)
├── .env.example        # Template for .env
└── README.md           # Project documentation
```

---

## 🎉 Success Checklist

- ✅ Virtual environment activated
- ✅ Dependencies installed (`pip install -r requirements.txt`)
- ✅ API key configured in `.env`
- ✅ Backend running (`python app.py`)
- ✅ Frontend opened in browser
- ✅ Form submits successfully
- ✅ Results display correctly

**You're ready to demo! 🎊**
