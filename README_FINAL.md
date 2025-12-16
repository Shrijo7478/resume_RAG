# 🚀 Resume Interview Bot - WORKING!

## ✅ Quick Start

```bash
streamlit run app_final.py
```

Open: http://localhost:8501

## 🎯 What This Does

- Loads your resume PDF
- Answers interview questions based ONLY on your resume
- Uses Google Gemini AI (no complex ML setup needed)
- Handles rate limits gracefully

## 📋 Setup

1. **Install dependencies:**
   ```bash
   pip install streamlit google-generativeai pypdf python-dotenv
   ```

2. **Add your API key to `.env`:**
   ```
   GOOGLE_API_KEY=your_key_here
   ```

3. **Put your resume in `data/resume.pdf`**

4. **Run the app:**
   ```bash
   streamlit run app_final.py
   ```

## 🚨 Rate Limits

**Free Tier:** 5 requests per minute
- Wait 1 minute between questions
- Or upgrade your Gemini API plan for unlimited usage

## 💡 Sample Questions

- "What are my key technical skills?"
- "Tell me about my work experience"
- "What projects have I worked on?"
- "What is my educational background?"

## ✅ Fixed Issues

- ❌ Segmentation fault → ✅ Minimal dependencies
- ❌ Rate limit crashes → ✅ Graceful handling with retry
- ❌ Complex setup → ✅ Simple 4-file solution

**Your bot is now working!** 🎉