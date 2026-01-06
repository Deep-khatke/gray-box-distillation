import streamlit as st
import pandas as pd
import numpy as np
import sympy
import matplotlib.pyplot as plt  # <--- NEW IMPORT
from extractor import FormulaExtractor
from formatter import FormulaFormatter
from model_loader import ModelHandler
from chatbot import FormulaExplainer

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Gray-Box AI Researcher", layout="wide")
st.title("🧠 Gray-Box Symbolic Distillation")

# --- SIDEBAR ---
with st.sidebar:
    st.header("⚙️ Configuration")
    generations = st.slider("Search Intensity (Generations)", 10, 50, 20)
    
    st.divider()
    st.header("🔑 AI Settings")
    api_key = st.text_input("Gemini API Key (Optional)", type="password")
    if not api_key:
        st.info("Get a free key at **aistudio.google.com** to enable the Chatbot.")

# Initialize the Chatbot
explainer = FormulaExplainer(api_key=api_key)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_formula" not in st.session_state:
    st.session_state.current_formula = None

# --- TABS ---
tab1, tab2 = st.tabs(["📂 Dataset Mode", "🤖 Model Upload Mode"])

# ==========================================
# TAB 1: DATASET (CSV)
# ==========================================
with tab1:
    st.markdown("### Reverse-Engineer from Raw Data")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"], key="csv_loader")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        
        if df.shape[1] < 2:
            st.error("Dataset needs at least 1 feature and 1 target.")
        else:
            X = df.iloc[:, :-1].values
            y = df.iloc[:, -1].values
            feature_names = list(df.columns[:-1])
            target_name = df.columns[-1]

            if st.button("🚀 Distill Formula from CSV"):
                with st.spinner("Analyzing CSV data..."):
                    engine = FormulaExtractor()
                    engine.model.generations = generations
                    engine.fit(X, y)
                    
                    raw_formula = engine.get_formula()
                    score = engine.score(X, y)
                    pretty_formula = FormulaFormatter().clean(raw_formula)
                    
                    # Save for chatbot
                    st.session_state.current_formula = sympy.latex(pretty_formula)
                    st.session_state.feature_names = feature_names

                st.success("Discovery Complete!")
                st.latex(f"{target_name} = " + str(st.session_state.current_formula))
                st.info(f"Accuracy: {score:.4f}")

                # --- VISUALIZATION ---
                st.subheader("📊 Visual Verification")
                fig, ax = plt.subplots(figsize=(10, 5))
                # Plot Actual
                ax.scatter(X[:, 0], y, color='blue', alpha=0.5, label='Actual Data')
                # Plot Predicted
                y_pred = engine.model.predict(X)
                ax.scatter(X[:, 0], y_pred, color='red', alpha=0.5, marker='x', label='Formula Prediction')
                ax.set_xlabel(feature_names[0])
                ax.set_ylabel(target_name)
                ax.legend()
                ax.set_title(f"Formula Fit: {feature_names[0]} vs {target_name}")
                st.pyplot(fig)

# ==========================================
# TAB 2: MODEL UPLOAD (PKL)
# ==========================================
with tab2:
    st.markdown("### Reverse-Engineer from Pre-Trained Model")
    uploaded_model = st.file_uploader("Upload Model (.pkl)", type=["pkl"], key="model_loader")

    if uploaded_model is not None:
        try:
            handler = ModelHandler(uploaded_model)
            n_features = handler.infer_feature_count()
            if n_features is None:
                n_features = st.number_input("Features expected:", min_value=1, value=2)

            if st.button("🚀 Distill Black-Box"):
                with st.spinner("Probing model..."):
                    X_probe, y_probe = handler.generate_probe_data(n_features)
                    
                    engine = FormulaExtractor()
                    engine.model.generations = generations
                    engine.fit(X_probe, y_probe)
                    
                    raw_formula = engine.get_formula()
                    score = engine.score(X_probe, y_probe)
                    pretty_formula = FormulaFormatter().clean(raw_formula)
                    
                    # Save for chatbot
                    st.session_state.current_formula = sympy.latex(pretty_formula)
                    st.session_state.feature_names = [f"x{i}" for i in range(n_features)]

                st.success("Black Box Decoded!")
                st.latex("f(x) = " + str(st.session_state.current_formula))
                st.metric("Fidelity", f"{score:.4f}")

                # --- VISUALIZATION ---
                st.subheader("📊 Visual Verification")
                fig, ax = plt.subplots(figsize=(10, 5))
                # Plot Actual (Probe Data)
                ax.scatter(X_probe[:, 0], y_probe, color='blue', alpha=0.5, label='Black Box Behavior')
                # Plot Predicted
                y_pred = engine.model.predict(X_probe)
                ax.scatter(X_probe[:, 0], y_pred, color='red', alpha=0.5, marker='x', label='Extracted Formula')
                ax.set_xlabel("Feature 0 (x0)")
                ax.set_ylabel("Model Output")
                ax.legend()
                ax.set_title("Fidelity Check: Black Box vs. White Box Formula")
                st.pyplot(fig)

        except Exception as e:
            st.error(f"Error: {e}")

# ==========================================
# 💬 GLOBAL CHATBOT INTERFACE
# ==========================================
st.divider()
st.subheader("💬 Chat with the Formula")

if st.session_state.current_formula:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about the formula..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = explainer.explain(
                    st.session_state.current_formula, 
                    prompt, 
                    st.session_state.get("feature_names", ["x", "y"])
                )
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

else:
    st.caption("Generate a formula first to start chatting.")