import streamlit as st
import os
import time
from dotenv import load_dotenv

st.set_page_config(page_title="Resume Interview Bot", page_icon="📄")
st.title("📄 Resume Interview Bot")

# Load environment
load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    st.error("❌ Add GOOGLE_API_KEY to your .env file")
    st.stop()

def get_resume_text():
    """Extract text from resume PDF"""
    try:
        from pypdf import PdfReader
        reader = PdfReader("data/resume.pdf")
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None

def ask_gemini_with_retry(question, resume_text):
    """Ask Gemini with rate limit handling"""
    try:
        import google.generativeai as genai
        
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        model = genai.GenerativeModel('gemini-2.5-flash')  # Use 1.5 instead of 2.5
        
        prompt = f"""Based on this resume:

{resume_text}

Answer this interview question in first person: {question}

If the information is not in the resume, say "I do not have this information in my resume."
"""
        
        # Try with rate limit handling
        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                error_msg = str(e)
                if "429" in error_msg or "quota" in error_msg.lower():
                    if attempt < max_retries - 1:
                        wait_time = 60  # Wait 1 minute
                        st.warning(f"Rate limit hit. Waiting {wait_time} seconds... (Attempt {attempt + 1}/{max_retries})")
                        time.sleep(wait_time)
                        continue
                    else:
                        return "❌ Rate limit exceeded. Please wait a few minutes and try again, or upgrade your Gemini API plan."
                else:
                    return f"Error: {error_msg}"
        
    except Exception as e:
        return f"Error: {e}"

# Rate limit info
st.info("ℹ️ **Gemini Free Tier Limits:** 5 requests per minute. If you hit the limit, wait 1 minute or upgrade your API plan.")

# Main app
if 'resume_text' not in st.session_state:
    if st.button("📄 Load Resume"):
        with st.spinner("Loading resume..."):
            resume_text = get_resume_text()
            if resume_text:
                st.session_state.resume_text = resume_text
                st.success("✅ Resume loaded!")
                st.rerun()

if 'resume_text' in st.session_state:
    # Show resume preview
    with st.expander("📄 Resume Preview"):
        st.text(st.session_state.resume_text[:500] + "..." if len(st.session_state.resume_text) > 500 else st.session_state.resume_text)
    
    question = st.text_input("Ask about your resume:", placeholder="What are my key skills?")
    
    # Sample questions
    st.write("**Sample Questions:**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("What are my key skills?"):
            st.session_state.current_question = "What are my key skills?"
        if st.button("Tell me about my experience"):
            st.session_state.current_question = "Tell me about my work experience"
    with col2:
        if st.button("What projects have I worked on?"):
            st.session_state.current_question = "What projects have I worked on?"
        if st.button("What is my education?"):
            st.session_state.current_question = "What is my educational background?"
    
    # Use sample question if clicked
    if 'current_question' in st.session_state:
        question = st.session_state.current_question
        del st.session_state.current_question
    
    if st.button("Get Answer") and question:
        with st.spinner("Generating answer... (This may take up to 1 minute if rate limited)"):
            answer = ask_gemini_with_retry(question, st.session_state.resume_text)
            st.write("**Answer:**")
            st.write(answer)
            
            # Show usage tip
            if "rate limit" not in answer.lower():
                st.success("💡 **Tip:** Wait 1 minute between questions to avoid rate limits")
else:
    st.info("👆 Click 'Load Resume' to start")
    
# Instructions
with st.expander("📖 How to Use"):
    st.write("""
    1. **Load Resume:** Click the button to load your PDF resume
    2. **Ask Questions:** Type interview questions or use sample buttons
    3. **Get Answers:** The bot will answer based only on your resume content
    4. **Rate Limits:** Free tier allows 5 requests per minute - wait between questions
    5. **Upgrade:** For unlimited usage, upgrade your Gemini API plan
    """)