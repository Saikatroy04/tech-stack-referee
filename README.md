# AWS Deployment Referee 🎯

An AI-powered web application that provides objective, personalized comparisons of AWS deployment options (EC2, Lambda, ECS) based on your specific requirements.

## ✅ STATUS: FRONTEND ↔️ BACKEND CONNECTED!

Your application is fully connected and ready to run. The form captures user inputs, sends them to the Flask backend, which calls OpenAI/Claude to generate AI-powered comparisons, and displays beautiful results.

## 🌟 Features

- **AI-Powered Analysis**: Real-time comparison generation using OpenAI GPT-4
- **Interactive Form**: User-friendly interface with real-time validation
- **Dynamic Results**: Personalized recommendations based on your inputs
- **Comprehensive Comparison**: Strengths, limitations, cost analysis, trade-offs, and best-fit scenarios
- **Beautiful UI**: Modern, responsive design with smooth animations
- **Backend Integration**: Flask API connected to frontend for seamless AI generation

## 📋 Quick Start (3 Steps)

### 1️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

### 2️⃣ Configure API Key

1. Get an OpenAI API key from https://platform.openai.com/api-keys
2. Open `.env` file
3. Replace `your_openai_api_key_here` with your actual key

### 3️⃣ Run the App

**Option A: Quick Start (Easiest)**
```bash
# Just double-click this file:
start-server.bat
```

**Option B: Manual Start**
```powershell
# Start backend
python app.py

# Open index.html in your browser
```

**That's it!** Visit `index.html` in your browser and start generating comparisons! 🎉

---

## 📋 Full Documentation

- **[CONNECTION_COMPLETE.md](CONNECTION_COMPLETE.md)** - Frontend-backend connection details ✅
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup and troubleshooting
- **[aws-deployment-comparison.md](aws-deployment-comparison.md)** - Reference content library

---

## 🔄 How It Works

```
┌──────────────┐
│   User fills │
│   web form   │
└──────┬───────┘
       │
       ▼
┌─────────────────┐
│  script.js      │ ── Captures inputs ──┐
│  (Frontend)     │                       │
└─────────────────┘                       │
                                          │ POST /api/compare
┌─────────────────────────────────────────┼───────────┐
│                                         ▼           │
│  ┌──────────────────────────────────────────────┐  │
│  │         Flask Backend (app.py)                │  │
│  │  - Receives user requirements                │  │
│  │  - Builds comprehensive AI prompt            │  │
│  │  - Calls OpenAI GPT-4 / Claude              │  │
│  └──────────────────────────────────────────────┘  │
│                      │                              │
│                      ▼                              │
│              ┌──────────────┐                       │
│              │  OpenAI API  │                       │
│              │   (GPT-4)    │                       │
│              └──────────────┘                       │
│                     │                               │
│                     ▼                               │
│              Returns JSON:                          │
│              {                                      │
│                "summary": "...",                    │
│                "ec2": {...},                        │
│                "lambda": {...},                     │
│                "ecs": {...},                        │
│                "tradeoffs": [...],                  │
│                "bestFit": {...}                     │
│              }                                       │
└──────────────────────────────────────────────────────┘
```

---

## ✅ CONNECTION STATUS

🟢 **FRONTEND ↔️ BACKEND: CONNECTED!**

The form now:
1. ✅ Captures user inputs (app type, traffic, budget, scalability, maintenance)
2. ✅ Sends them to Flask backend via HTTP POST
3. ✅ Backend calls OpenAI/Claude AI to generate comparison
4. ✅ Returns structured JSON response
5. ✅ Frontend displays beautiful results

---

## 📋 What You Need to Do

### 1️⃣ Get an OpenAI API Key

Visit https://platform.openai.com/api-keys and create an account to get your API key.

### 2️⃣ Add API Key to `.env` File

Open `.env` and replace:
```
OPENAI_API_KEY=your_openai_api_key_here
```

With your actual key:
```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
```

### 3️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4️⃣ Start the Application

**Option 1: Quick Start (Easiest)**
```powershell
# Double-click this file:
start-server.bat
```

**Option 2: Manual Start**
```powershell
# Terminal 1 - Start backend
python app.py

# Then open index.html in your browser
```

---

## 🎯 How It Works

```
┌──────────────┐      ┌──────────────┐      ┌─────────────┐      ┌──────────────┐
│              │      │              │      │             │      │              │
│  index.html  │─────▶│  script.js   │─────▶│   app.py    │─────▶│  OpenAI API  │
│  (Form UI)   │      │ (Frontend)   │      │  (Backend)  │      │   (GPT-4)    │
│              │      │              │      │             │      │              │
└──────────────┘      └──────────────┘      └──────┬──────┘      └──────┬───────┘
                                                     │                     │
                                                     └──── Returns ────────┘
                                                           JSON data
```

**Connection Status: ✅ CONNECTED**

---

## 🏗️ Architecture

```
┌─────────────────────┐
│   User fills form   │
│    (index.html)     │
└──────────┬──────────┘
           │
           ▼
┌──────────────────────┐
│    script.js         │
│  - Validates input   │
│  - Calls backend API │
└──────────┬───────────┘
           │ POST /api/compare
           ▼
┌─────────────────────────┐
│   Flask Backend         │
│   (app.py)              │
│   - Receives inputs     │
│   - Builds AI prompt    │
│   - Calls OpenAI API    │
└──────────┬──────────────┘
           │
           ▼
┌──────────────────────────┐
│      OpenAI GPT-4        │
│  Generates Comparison    │
└──────────┬───────────────┘
           │
           ▼
┌─────────────────────────┐
│  Structured JSON Result │
└─────────────────────────┘
           │
           ▼
┌────────────────────────┐
│  Frontend displays     │
│  beautiful comparison  │
└────────────────────────┘
```

---

## 🎯 What It Does

This tool acts as a **neutral referee** (not a recommender) by:

1. **Capturing Requirements**: Collects your application constraints via an interactive form
2. **AI Analysis**: Sends requirements to OpenAI/Claude for comprehensive analysis
3. **Objective Comparison**: Presents trade-offs for EC2, Lambda, and ECS
4. **Context-Based Guidance**: Explains when each option makes sense (no "best" choice declared)

---

## 📦 Installation & Setup

### 1. Install Dependencies

```powershell
# Make sure you're in the project directory
cd "c:\Users\Saikat Roy\OneDrive\Desktop\Tech Stack Referee"

# Activate virtual environment (if not already active)
.venv\Scripts\Activate.ps1

# Install required packages
pip install -r requirements.txt
```

### 2. Configure API Key

**Get your OpenAI API key:**
1. Visit https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-proj-...`)

**Add to your project:**
1. Open `.env` file in this folder
2. Replace `your_openai_api_key_here` with your actual key:
   ```
   OPENAI_API_KEY=sk-proj-YOUR-ACTUAL-KEY-HERE
   ```
3. Save the file

---

## 🎮 Running the Application

### Quick Start (Recommended)

**Double-click:** `start-server.bat`
- Checks if API key is configured
- Starts Flask backend on http://localhost:5000
- Keep the window open while using the app

**Then:** Open `index.html` in your browser

### Manual Start

**Terminal 1 - Backend:**
```powershell
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

2. **Open the frontend**

Open `index.html` in your browser, or run:

```powershell
Start-Process "index.html"
```

3. **Use the application**

- Fill out all 5 form fields
- Click "Generate Comparison"
- Wait for AI analysis (5-10 seconds)
- Review your personalized comparison!

## 📁 Project Structure

```
Tech Stack Referee/
├── app.py              # Flask backend with AI integration
├── index.html          # Frontend interface
├── styles.css          # Styling
├── script.js           # Frontend logic
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🔧 API Configuration

### Using OpenAI (Default)

The app uses GPT-4o by default. In [app.py](app.py):

```python
model="gpt-4o"  # or "gpt-3.5-turbo" for cheaper/faster
```

### Using Claude Instead

To use Anthropic Claude, modify [app.py](app.py):

1. Replace the `generate_ai_comparison()` call with `generate_ai_comparison_claude()`
2. Set `ANTHROPIC_API_KEY` in your `.env` file

## 🎨 User Inputs

The tool asks 5 simple questions:

1. **Application Type**: EC2, Lambda, or ECS preference
2. **Expected Traffic**: Low, Medium, or High
3. **Budget Priority**: Low cost, Balanced, or Performance-focused
4. **Scalability Importance**: Low, Medium, or High
5. **Maintenance Preference**: Minimal, Moderate, or Full control

## 📊 Output Structure

For every comparison, you get:

1. **Summary** (2-3 sentences)
2. **Detailed Analysis** for each service:
   - Strengths
   - Limitations
   - Cost considerations
   - Scalability analysis
   - Maintenance requirements
3. **Trade-off Table** comparing key features
4. **Best-Fit Scenarios** (no winner declared)

## 🛠️ Troubleshooting

### "API Error" message

- Make sure Flask is running: `python app.py`
- Check the terminal for error messages
- Verify your API key in `.env` is correct

### CORS errors

- Ensure flask-cors is installed
- Frontend must access backend via `http://localhost:5000`

### "Module not found" errors

```powershell
pip install --upgrade -r requirements.txt
```

## 💡 Customization

### Change AI Model

Edit [app.py](app.py), line with `model=`:

```python
model="gpt-3.5-turbo"  # Faster, cheaper
model="gpt-4o"          # Better quality
```

### Modify Prompt

Edit the `build_comparison_prompt()` function in [app.py](app.py) to customize how the AI generates comparisons.

### Adjust UI

- Colors/styles: Edit [styles.css](styles.css)
- Form fields: Edit [index.html](index.html)
- Display logic: Edit [script.js](script.js)

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

---

**Built with Flask, JavaScript, and AI** 🚀
