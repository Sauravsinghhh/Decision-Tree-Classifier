import gradio as gr
from model_utils import classifier

# Custom CSS for a professional, glassmorphic look
custom_css = """
body {
    background-color: #0f172a;
}
.gradio-container {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 20px;
    color: white;
}
.main-title {
    text-align: center;
    font-size: 2.5rem;
    font-weight: 800;
    margin-bottom: 0.5rem;
    background: linear-gradient(90deg, #60a5fa, #a855f7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.sub-title {
    text-align: center;
    font-size: 1.1rem;
    color: #94a3b8;
    margin-bottom: 2rem;
}
.predict-btn {
    background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
    border: none !important;
    color: white !important;
    font-weight: bold !important;
    transition: transform 0.2s !important;
}
.predict-btn:hover {
    transform: scale(1.02);
}
.output-box {
    background: rgba(0, 0, 0, 0.2) !important;
    border-radius: 12px !important;
    padding: 15px !important;
    font-size: 1.2rem !important;
    text-align: center !important;
    color: #f8fafc !important;
}
"""

def predict(texture, color):
    result = classifier.predict(texture, color)
    icon = "🍎" if result == "Apple" else "🍊"
    return f"## {icon} Prediction: {result}"

with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    with gr.Column(elem_classes="gradio-container"):
        gr.Markdown("# 🍎 Fruit Finder AI 🍊", elem_classes="main-title")
        gr.Markdown("Identify your fruit using our advanced Decision Tree classifier", elem_classes="sub-title")
        
        with gr.Row():
            with gr.Column():
                texture = gr.Dropdown(
                    choices=["Smooth", "Bumpy"], 
                    label="Surface Texture",
                    info="What does the skin feel like?"
                )
                color = gr.Dropdown(
                    choices=["Red", "Orange"], 
                    label="Fruit Color",
                    info="What is the dominant color?"
                )
                btn = gr.Button("Analyze Fruit", elem_classes="predict-btn")
            
            with gr.Column():
                output = gr.Markdown(
                    "### Result will appear here...", 
                    elem_classes="output-box"
                )
        
        gr.Markdown(
            "---",
        )
        gr.Markdown(
            "### How it works\n"
            "Our model uses a **Decision Tree** trained on structural fruit characteristics to differentiate between Apples and Oranges."
        )

    btn.click(fn=predict, inputs=[texture, color], outputs=output)

if __name__ == "__main__":
    demo.launch()
