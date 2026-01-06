\# 🧠 Gray-Box Symbolic Distillation Framework

\### A Conversational Interface for Reverse-Engineering Black-Box AI Models



\[!\[Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

\[!\[Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat\&logo=Streamlit\&logoColor=white)](https://streamlit.io/)

\[!\[Gemini API](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=flat\&logo=google\&logoColor=white)](https://ai.google.dev/)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)



\## 📖 Overview



Artificial Intelligence models, particularly ensemble methods like Random Forests and Deep Neural Networks, often achieve high predictive accuracy at the cost of interpretability. They function as "black boxes," opaque decision-making systems that are difficult to trust in high-stakes domains like healthcare or finance.



The \*\*Gray-Box Symbolic Distillation Framework\*\* addresses this by converting these complex models back into human-readable mathematical formulas. It employs a hybrid approach:

1\.  \*\*Symbolic Regression (Genetic Programming):\*\* To discover the governing mathematical law behind a dataset or model.

2\.  \*\*Generative AI (Google Gemini 1.5/2.5):\*\* To act as a semantic translator, explaining the discovered math in plain English through a conversational interface.



Unlike existing tools (e.g., LIME or SHAP) that provide local approximations, this framework aims to extract the global functional form of the model.



---



\## ✨ Key Features



\* \*\*📂 Dataset Distillation Mode:\*\* Upload any raw CSV dataset. The engine will discover the hidden mathematical law governing the relationship between features and the target variable.

\* \*\*🤖 Black-Box Model Probing Mode:\*\* Upload a pre-trained Scikit-learn model (`.pkl`). The system uses a "Teacher-Student" probing technique to generate synthetic data, query the black box, and reverse-engineer its internal logic without needing the original training data.

\* \*\*💬 Conversational AI Interface:\*\* Don't just get a formula; chat with it. Integrated with Google's Gemini API to answer questions like \*"What happens if I double feature X?"\* based on the extracted math.

\* \*\*📊 Visual Verification:\*\* Automatically generates plots comparing the actual data/model behavior against the extracted formula's predictions, providing visual proof of fidelity ($R^2$ score).

\* \*\*LaTeX Formatting:\*\* Converts raw computational outputs into clean, academic-standard mathematical notation.



---



\## ⚙️ System Architecture



The system is composed of three main computational phases:



1\.  \*\*Ingestion \& Probing Engine:\*\* Handles data loading and executes the teacher-student probing strategy for black-box models.

2\.  \*\*Evolutionary Core:\*\* Utilizes Genetic Programming (`gplearn`) to evolve a population of mathematical formulas to fit the data.

3\.  \*\*Semantic Interface:\*\* Formats the result using SymPy and interfaces with the LLM for natural language explanation.



\*(Note: Include your system architecture diagram image here if you have it saved in the repo, e.g., `!\[System Architecture](docs/architecture.png)`)\*



---



\## 🛠️ Installation \& Setup



\### Prerequisites

\* Python 3.9 or higher

\* A Google AI Studio API Key (Optional, but required for the chatbot feature). Get one for free \[here](https://aistudio.google.com/app/apikey).



\### Steps



1\.  \*\*Clone the Repository\*\*

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/yourusername/gray-box-distillation.git](https://github.com/yourusername/gray-box-distillation.git)

&nbsp;   cd gray-box-distillation

&nbsp;   ```



2\.  \*\*Create and Activate Virtual Environment (Recommended)\*\*

&nbsp;   ```bash

&nbsp;   # Windows

&nbsp;   python -m venv venv

&nbsp;   .\\venv\\Scripts\\activate



&nbsp;   # macOS/Linux

&nbsp;   python3 -m venv venv

&nbsp;   source venv/bin/activate

&nbsp;   ```



3\.  \*\*Install Dependencies\*\*

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```

&nbsp;   \*(Note: If you don't have a requirements.txt yet, install these manually: `pip install streamlit numpy pandas scikit-learn gplearn sympy matplotlib google-generativeai`)\*



---



\## 🚀 Usage Guide



1\.  \*\*Run the Streamlit App\*\*

&nbsp;   ```bash

&nbsp;   streamlit run app.py

&nbsp;   ```

&nbsp;   The application will open automatically in your default web browser (usually at `http://localhost:8501`).



2\.  \*\*Configure AI (Optional)\*\*

&nbsp;   On the left sidebar, enter your \*\*Google Gemini API Key\*\*. Without this key, the chatbot will run in "Simulation Mode" and provide generic answers.



3\.  \*\*Choose Your Mode\*\*

&nbsp;   \* \*\*Dataset Mode:\*\* Use this if you have raw data (`.csv`) and want to find the formula that fits it.

&nbsp;   \* \*\*Model Upload Mode:\*\* Use this if you have a trained `.pkl` model and want to understand how it works.



4\.  \*\*Distill \& Interact\*\*

&nbsp;   Click the "Distill" button. Once the formula is discovered, scroll down to the chat interface to ask questions about the result.



---





\## 🧠 Technology Stack



\* \*\*Frontend:\*\* \[Streamlit](https://streamlit.io/) (Python-based web framework)

\* \*\*Core Engine:\*\* \[gplearn](https://gplearn.readthedocs.io/) (Genetic Programming in Python)

\* \*\*Data Manipulation:\*\* Pandas, NumPy

\* \*\*Machine Learning utilities:\*\* Scikit-learn

\* \*\*Mathematics \& Formatting:\*\* SymPy, Matplotlib

\* \*\*AI Explanation:\*\* \[Google Generative AI SDK](https://pypi.org/project/google-generativeai/) (Gemini 1.5/2.5)



---



\## 📄 License



This project is licensed under the MIT License - see the \[LICENSE](LICENSE) file for details.



---



\## 👥 Contributors



Deep Khatke ,Swayam, Yug ,Murli , Suyog 

