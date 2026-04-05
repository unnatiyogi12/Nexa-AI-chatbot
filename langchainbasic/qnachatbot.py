import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories import StreamlitChatMessageHistory

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Nexa AI | Next-Gen Interface",
    page_icon="🔮",
    layout="wide"
)

# ---------------- PRE-LOAD STYLES (NO CONTENT GAPS) ----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Foundation */
    .stApp {
        background: #0B0E14; 
        font-family: 'Inter', sans-serif;
    }

    /* Force visibility on all text */
    h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown {
        color: #F1F5F9 !important;
    }

    /* Sidebar - Glassmorphism */
    [data-testid="stSidebar"] {
        background-color: #111827 !important;
        border-right: 1px solid #1F2937;
    }
    
    [data-testid="stSidebar"] .stMarkdown p, 
    [data-testid="stSidebar"] label {
        color: #94A3B8 !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    
    /* Header Styling */
    .main-header {
        background: linear-gradient(90deg, #FFFFFF 0%, #818CF8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3.5rem;
        margin-bottom: 0px;
    }

    /* Chat Message Bubbles - High Contrast */
    [data-testid="stChatMessage"] {
        background-color: #161B22 !important;
        border: 1px solid #30363D !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin-bottom: 1rem !important;
    }

    /* Assistant specific styling */
    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: #1F2937 !important;
        border-left: 4px solid #6366F1 !important;
    }

    /* Feature Cards */
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
        border-radius: 15px;
        transition: 0.3s;
    }
    .feature-card:hover {
        border-color: #6366F1;
        background: rgba(99, 102, 241, 0.05);
        transform: translateY(-3px);
    }

    /* Inputs & Selectboxes */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #0B0E14 !important;
        color: white !important;
        border: 1px solid #30363D !important;
    }

    /* Chat Input Bar */
    .stChatInputContainer {
        padding-bottom: 20px;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        background: #4F46E5;
        color: white;
        border: none;
        padding: 10px;
        font-weight: 600;
    }
    .stButton>button:hover {
        background: #4338CA;
        color: white;
    }

    /* Hide Default UI */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR SETUP ----------------
with st.sidebar:
    st.markdown("<h2 style='color: #818CF8; margin-bottom: 0;'>🔮 NEXA CORE</h2>", unsafe_allow_html=True)
    
    st.markdown("<p style='color: #64748B; font-size: 0.8rem;'>v2.5 Professional Edition</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    api_key = st.text_input("🔑 Groq API Key", type="password", help="Enter your key from console.groq.com")
    
    model_name = st.selectbox(
        "🤖 AI Model",
        ["llama-3.1-8b-instant", "llama-3.1-70b-versatile", "gemma2-9b-it"],
        index=0
    )

    temp = st.slider("🌡️ Creativity", 0.0, 1.0, 0.7)
    
    st.markdown("---")
    if st.button("🗑️ Clear Memory"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("<br>"*3, unsafe_allow_html=True)
    st.success("System: Secure Mode")

# ---------------- MAIN APP UI ----------------
st.markdown("<h1 class='main-header'>Nexa AI 🤖</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94A3B8; font-size: 1.2rem; margin-top: -10px;'>High-Performance Intelligent Interface</p>", unsafe_allow_html=True)

# Initialize History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show Landing Cards if no chat
if not st.session_state.messages:
    st.info("💡 Start a conversation with Nexa AI...")
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    features = [
        ("⚡ LPU Speed", "Sub-second response latency via Groq infrastructure."),
        ("🧠 Contextual", "Advanced memory retention for complex reasoning."),
        ("🛡️ Enterprise", "Clean, modern UI designed for professional resumes.")
    ]
    for i, col in enumerate([col1, col2, col3]):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <h4 style="color: #818CF8; margin-bottom: 10px;">{features[i][0]}</h4>
                <p style="color: #94A3B8; font-size: 0.9rem; line-height: 1.4;">{features[i][1]}</p>
            </div>
            """, unsafe_allow_html=True)

# ---------------- LLM CORE ----------------
def get_chain(key, model, t):
    if not key: return None
    try:
        llm = ChatGroq(groq_api_key=key, model_name=model, temperature=t)
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are Nexa AI, a professional assistant. Be concise, expert-level, and helpful."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}")
        ])
        return prompt | llm | StrOutputParser()
    except:
        return None

# Display Conversation History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input Logic
if prompt := st.chat_input("Ask Nexa AI anything..."):
    if not api_key:
        st.warning("⚠️ Please provide a Groq API Key in the sidebar.")
    else:
        # User Message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Assistant Response
        with st.chat_message("assistant"):
            response_container = st.empty()
            full_response = ""
            
            chain = get_chain(api_key, model_name, temp)
            if chain:
                try:
                    # Provide history to the chain
                    history = st.session_state.messages[:-1]
                    for token in chain.stream({"question": prompt, "history": history}):
                        full_response += token
                        response_container.markdown(full_response + "▊")
                    
                    response_container.markdown(full_response)
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                except Exception as e:
                    st.error(f"Error: {e}")

# ---------------- FOOTER ----------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: #475569; border-top: 1px solid #1F2937; padding-top: 20px; font-size: 0.8rem;">
    Nexa Intelligent Systems © 2026 | Built with LangChain + Groq
</div>
""", unsafe_allow_html=True)