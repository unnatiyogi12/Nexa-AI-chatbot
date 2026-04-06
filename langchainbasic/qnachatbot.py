import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Nexa AI",
    layout="wide",
    initial_sidebar_state="expanded" # Mobile par menu button aur arrow ensure karega
)

# ---------------- PRE-LOAD STYLES (MOBILE RESPONSIVE) ----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Foundation */
    .stApp {
        background: #0B0E14; 
        font-family: 'Inter', sans-serif;
    }

    /* Fix Header for Mobile Menu Button */
    header[data-testid="stHeader"] {
        background-color: rgba(11, 14, 20, 0.8) !important;
        visibility: visible !important; /* MUST BE VISIBLE FOR MOBILE MENU */
    }

    /* Force visibility on all text */
    h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown {
        color: #F1F5F9 !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #111827 !important;
        border-right: 1px solid #1F2937;
    }
    
    /* Header Styling - Responsive Size */
    .main-header {
        background: linear-gradient(90deg, #FFFFFF 0%, #818CF8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: clamp(2rem, 8vw, 3.5rem); /* Responsive font size */
        margin-bottom: 5px;
    }

    /* Feature Cards - Mobile Friendly */
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 10px;
        height: 100%;
    }

    /* Responsive Columns Fix */
    @media (max-width: 768px) {
        .stChatMessage {
            padding: 1rem !important;
        }
        .main-header {
            text-align: center;
        }
        p { text-align: center; }
    }

    /* Chat Message Bubbles */
    [data-testid="stChatMessage"] {
        background-color: #161B22 !important;
        border: 1px solid #30363D !important;
        border-radius: 12px !important;
        margin-bottom: 1rem !important;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: #1F2937 !important;
        border-left: 4px solid #6366F1 !important;
    }

    /* Hide Default Branding but keep the menu */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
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

    st.markdown("<br>", unsafe_allow_html=True)
    st.success("System: Secure Mode")

# ---------------- MAIN APP UI ----------------
st.markdown("<h1 class='main-header'>Nexa AI 🤖</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94A3B8; font-size: 1.1rem; margin-top: -10px;'>High-Performance Intelligent Interface</p>", unsafe_allow_html=True)

# Initialize History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show Landing Cards if no chat
if not st.session_state.messages:
    st.info("💡 Start a conversation with Nexa AI... (Check sidebar for settings)")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Responsive Grid for Features
    col1, col2, col3 = st.columns([1, 1, 1])
    features = [
        ("⚡ LPU Speed", "Sub-second response latency via Groq."),
        ("🧠 Contextual", "Advanced memory for complex reasoning."),
        ("🛡️ Enterprise", "Clean, modern UI for professionals.")
    ]
    
    with col1:
        st.markdown(f'<div class="feature-card"><h4 style="color: #818CF8;">{features[0][0]}</h4><p style="font-size: 0.85rem;">{features[0][1]}</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="feature-card"><h4 style="color: #818CF8;">{features[1][0]}</h4><p style="font-size: 0.85rem;">{features[1][1]}</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="feature-card"><h4 style="color: #818CF8;">{features[2][0]}</h4><p style="font-size: 0.85rem;">{features[2][1]}</p></div>', unsafe_allow_html=True)

# ---------------- LLM CORE ----------------
def get_chain(key, model, t):
    if not key: return None
    try:
        llm = ChatGroq(groq_api_key=key, model_name=model, temperature=t)
        prompt_tmpl = ChatPromptTemplate.from_messages([
            ("system", "You are Nexa AI, a professional assistant. Be concise and expert-level."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}")
        ])
        return prompt_tmpl | llm | StrOutputParser()
    except:
        return None

# Display Conversation History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input Logic
if prompt := st.chat_input("Ask Nexa AI anything..."):
    if not api_key:
        st.error("🔑 Error: API Key missing. Open the sidebar (top-left menu) to enter it.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response_container = st.empty()
            full_response = ""
            
            chain = get_chain(api_key, model_name, temp)
            if chain:
                try:
                    # Logic to pass correct history format
                    history_objs = []
                    for m in st.session_state.messages[:-1]:
                        history_objs.append((m["role"], m["content"]))

                    for token in chain.stream({"question": prompt, "history": history_objs}):
                        full_response += token
                        response_container.markdown(full_response + "▊")
                    
                    response_container.markdown(full_response)
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                except Exception as e:
                    st.error(f"Execution Error: {e}")

# ---------------- FOOTER ----------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<div style="text-align: center; color: #475569; border-top: 1px solid #1F2937; padding-top: 20px; font-size: 0.75rem;">Nexa Intelligent Systems © 2026</div>', unsafe_allow_html=True)