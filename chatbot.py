import google.generativeai as genai
import os

class FormulaExplainer:
    def __init__(self, api_key=None):
        """
        Initializes the LLM. 
        If no API key is provided, it runs in 'Simulation Mode'.
        """
        self.api_key = api_key
        self.is_active = False

        if self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-2.5-flash')
                self.is_active = True
            except Exception as e:
                print(f"⚠️ API Error: {e}")
    
    def explain(self, formula, user_question, feature_names):
        """
        Sends the formula and question to the LLM.
        """
        # 1. SIMULATION MODE (If no key is used)
        if not self.is_active:
            return (
                "🔒 **AI Mode Inactive** (No API Key detected).\n\n"
                "**Simulation Answer:**\n"
                f"The formula **{formula}** suggests a linear relationship. "
                f"If you increase **{feature_names[0]}**, the output increases proportionally. "
                "To get real AI answers, please enter a Google Gemini API key in the sidebar."
            )

        # 2. REAL AI MODE
        prompt = f"""
        You are a helpful Data Science Assistant. 
        
        CONTEXT:
        We have reverse-engineered a black-box AI model.
        The discovered mathematical formula is: {formula}
        The input features are named: {feature_names}
        
        USER QUESTION: 
        "{user_question}"
        
        INSTRUCTION:
        Explain the answer clearly. If the user asks about variable impact, use the formula's coefficients to explain.
        Do not use LaTeX formatting for simple text, but use it for equations.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"❌ Error communicating with AI: {e}"