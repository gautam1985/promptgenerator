import streamlit as st
from st_copy_to_clipboard import st_copy_to_clipboard

# 1. App Title
st.title("🎯 Smart Prompt Architect")
st.subheader("Build optimized prompts for Gemini, ChatGPT, Claude, and Grok")

# 2. Database of AI Recommendations
AI_RECOMMENDATIONS = {
    "Code Debugging & Technical Writing": "Anthropic Claude 3.5 Sonnet",
    "Real-time Research & Data Analysis": "Google Gemini 1.5 Pro",
    "Creative Writing & General Logic": "OpenAI ChatGPT-4o",
    "Fast Coding & Open-source Inference": "Meta Llama 3 (via Groq)",
    "Multimodal Tasks (Text + Images)": "Google Gemini 1.5 Pro",
    "Resume Building & Career Advice": "OpenAI ChatGPT-4o",
    "Writing Letters & Emails": "Google Gemini Flash 2.0",
}

# 3. User Inputs
purpose = st.selectbox("What is the primary purpose of your prompt?", list(AI_RECOMMENDATIONS.keys()))

# Suggest the AI based on the selected purpose
suggested_ai = AI_RECOMMENDATIONS[purpose]
st.info(f"💡 **Recommended AI for this task:** {suggested_ai}")

# Collect Prompt Elements (CO-STAR framework light)
role = st.text_input("Role", placeholder="e.g., You are an expert Python developer.")
context = st.text_area("Context", placeholder="e.g., I am a beginner Python developer working on a budget tracking app.")
objective = st.text_input("Objective", placeholder="e.g., Write a function to calculate monthly expenses.")
style = st.text_input("Style/Tone", placeholder="e.g., Professional, with clear code comments.")
response_format = st.selectbox("Desired Output Format", ["Code Block with explanations", "Step-by-step Guide", "Markdown Table", "Paragraphs"])

# 4. Generate Prompt Logic
if st.button("Generate Structured Prompt"):
    # Construct the final prompt
    final_prompt = f"""
# ROLE
{role}

# CONTEXT
{context}

# OBJECTIVE
{objective}

# STYLE & TONE
{style}

# RESPONSE FORMAT
Return the output strictly as a {response_format}.
"""
    
    st.success("🎉 Your optimized prompt is ready!")
    st.text_area("Copy the text below:", value=final_prompt.strip(), height=250)
    
    st_copy_to_clipboard(
    text=final_prompt.strip(),
    before_copy_label="📋 Copy to Clipboard",
    after_copy_label="✅ Copied!"
)