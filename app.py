import streamlit as st
from groq import Groq

# --------- Page Setup ----------
st.set_page_config(
    page_title="AI Social Media Agent",
    page_icon="🚀",
    layout="centered"
)

# --------- API Client ----------
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

# --------- Sidebar ----------
with st.sidebar:
    st.title("⚙️ Settings")
    st.markdown("Adjust options for your content plan.")
    
    platform = st.multiselect(
        "Select platforms",
        ["Instagram", "Facebook", "LinkedIn", "Twitter/X", "YouTube", "TikTok"],
        default=["Instagram", "Facebook"]
    )
    
    tone = st.selectbox(
        "Content tone",
        ["Friendly", "Professional", "Funny", "Inspirational", "Bold"],
        index=0
    )
    
    days = st.slider(
        "Number of days of content",
        min_value=3,
        max_value=10,
        value=5
    )
    
    add_hashtags = st.checkbox("Include hashtag suggestions", value=True)
    add_captions = st.checkbox("Include ready-to-post captions", value=True)

# --------- Main Content ----------
st.title("🚀 AI Social Media Agent")
st.caption("Generate a multi-day content plan for your brand using Groq models.")

st.subheader("🧩 Brand Details")
brand = st.text_area(
    "Describe your brand, target audience, and goals",
    placeholder="Example: We are a skincare brand for young women focusing on natural ingredients and acne care..."
)

st.subheader("🎯 Content Goal (optional)")
goal = st.text_input(
    "What is your main goal?",
    placeholder="Example: Increase Instagram followers, drive website traffic, boost product sales..."
)

generate = st.button("✨ Generate Content Plan")

# --------- Generation Logic ----------
if generate:
    if brand.strip() == "":
        st.warning("Please enter your brand description first.")
    else:
        with st.spinner("Generating your content plan..."):
            
            platform_text = ", ".join(platform) if platform else "any platform"

            extra_options = []
            if add_hashtags:
                extra_options.append("Include specific, relevant hashtags for each post.")
            if add_captions:
                extra_options.append("Write ready-to-post captions.")
            
            extras_text = " ".join(extra_options) if extra_options else ""

            prompt = f"""
You are an expert social media strategist.

Create a {days}-day content plan for this brand:
{brand}

Platforms: {platform_text}
Tone: {tone}
Goal: {goal if goal.strip() else "General growth and engagement"}

For each day include:
- Platform
- Content type (reel, post, story, carousel, etc.)
- Short idea description
- Caption text
- Call-to-action

{extras_text}

Format clearly with headings and bullet points.
"""

            try:
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )

                content = response.choices[0].message.content

                st.success("Here is your AI-generated content plan:")
                st.markdown("---")
                st.markdown(content)

            except Exception as e:
                st.error("Something went wrong while generating the content plan.")
                st.text(f"Error details: {e}")
else:
    st.info("Fill in your brand details and click ‘✨ Generate Content Plan’ to see the magic.")
