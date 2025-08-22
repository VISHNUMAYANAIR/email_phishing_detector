#!/usr/bin/env python
# coding: utf-8

# In[1]:

import gradio as gr
import joblib
import os

# --- Load Models ---
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
svm_model = joblib.load(os.path.join(MODEL_DIR,"models", "svm_model.pkl"))
vectorizer = joblib.load(os.path.join(MODEL_DIR,"models", "vectorizer.pkl"))


# === Prediction function ===
def predict_email(email_text):
    X = vectorizer.transform([email_text])
    prediction = svm_model.predict(X)[0]

    if prediction == 1:
        return "<span style='color:red; font-weight:bold;'>🚨 Phishing Email Detected!</span>"
    else:
        return "<span style='color:green; font-weight:bold;'>✅ Safe Email</span>"

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("<h1 style='text-align:center;'>📧 Email Phishing Detector</h1>")
    gr.Markdown("Enter an email text and let the model classify it as **Phishing** or **Safe**.")

    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(label="Email Content", lines=8, placeholder="Paste email text here...")
            submit_btn = gr.Button("🔍 Analyze Email", variant="primary")
        
        with gr.Column():
            result = gr.HTML(label="Result")

    submit_btn.click(
        fn=predict_email,
        inputs=text_input,
        outputs=result
    )

if __name__ == "__main__":
    demo.launch(share=True)