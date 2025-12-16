# 📄 Resume Interview Bot

AI-powered RAG application that helps you practice interview questions based on your resume content using Google Gemini AI.

## 🚀 Features

- Upload PDF resume and get AI-powered interview answers
- Contextual responses based only on your resume content
- Rate limit handling for Gemini API free tier
- User-friendly Streamlit interface
- Sample interview questions included

## 🛠️ Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shrijo7478/resume_RAG.git
   cd resume_RAG
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your Google Gemini API key
   ```

4. **Add your resume:**
   ```bash
   mkdir data
   # Copy your resume.pdf to data/resume.pdf
   ```

5. **Run the app:**
   ```bash
   streamlit run app_final.py
   ```

## 📋 Usage

1. Open http://localhost:8501
2. Click "Load Resume" to process your PDF
3. Ask interview questions or use sample buttons
4. Get AI-generated answers based on your resume

## 🔑 API Setup

Get your free Gemini API key:
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file

## ⚠️ Rate Limits

- **Free tier:** 5 requests per minute
- **Solution:** Wait 1 minute between questions
- **Upgrade:** Get unlimited usage with paid plan

## 🛡️ Privacy

- Your resume and API key stay local
- No data is stored or shared
- All processing happens on your machine

## 🔧 Tech Stack

- **Frontend:** Streamlit
- **AI:** Google Gemini API
- **PDF Processing:** PyPDF
- **Language:** Python

## 📝 Sample Questions

- "What are my key technical skills?"
- "Tell me about my work experience"
- "What projects have I worked on?"
- "What is my educational background?"

## 🤝 Contributing

Feel free to open issues or submit pull requests!

## 📄 License

MIT License - feel free to use for personal or commercial projects.