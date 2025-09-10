"""Home tab interface for the AI Academic Assistant using Gradio."""

import gradio as gr
from interface.tabs.generate_topics.topics import render_topics_section
from interface.tabs.home.logic import process_file, reset_interface

def create_interface(icon_b64="", upload_b64="", calendar_b64="", brain_b64=""):
    """Create the Home tab interface with upload, processing, and topic sections."""
    # --- Upload Section ---
    with gr.Column(visible=True, elem_id="upload-section") as upload_section:
        gr.HTML(f"""
<section class="hero">
  <div class="icon-badge">
    <img class="wiggle-icon" src="data:image/png;base64,{icon_b64}" />
    <span class="brand-pill">AI-Academic Assistant</span>
  </div>
  <h1>Your Personal <span class="gradient-text">Study Assistant</span></h1>
  <p>Transform your course outlines into personalized study plans. Get instant, simplified explanations.</p>
</section>

<section class="steps-section">
  <h2>Simple. <span class="highlight">Smart</span>. Sharp.</h2>
  <p>Get started in just 3 easy steps</p>
  <div class="steps-grid">
    <div class="step-card">
      <div class="step-number">01</div>
      <div class="step-icon"><img src="data:image/png;base64,{upload_b64}" alt="Upload" /></div>
      <div class="step-title">Upload Your Course</div>
      <div class="step-desc">Upload your course outline or syllabus.</div>
    </div>
    <div class="step-card">
      <div class="step-number">02</div>
      <div class="step-icon"><img src="data:image/png;base64,{calendar_b64}" alt="Calendar" /></div>
      <div class="step-title">Get Your Study Plan</div>
      <div class="step-desc">Receive a personalized schedule with manageable sessions.</div>
    </div>
    <div class="step-card">
      <div class="step-number">03</div>
      <div class="step-icon"><img src="data:image/png;base64,{brain_b64}" alt="Brain" /></div>
      <div class="step-title">Learn</div>
      <div class="step-desc">Study with AI‑powered explanations and master each topic.</div>
    </div>
  </div>
</section>

<section class="section-hero">
  <div class="badge">AI Academic Assistant</div>
  <h2>Upload Your <span class="brand">Course Outline</span></h2>
  <p>Automatically extract topics</p>
</section>
        """)

        file_input = gr.File(
            label="📍 Select Files",
            file_types=[".pdf", ".pptx"],
            file_count="single"
        )

    # --- Processing Section ---
    with gr.Column(visible=False, elem_id="processing-section") as processing_section:
        gr.HTML('''
        <div class="processing-container">
            <div class="spinner"></div>
            <h3>Analyzing Your Document</h3>
            <p>Processing your file...</p>
        </div>
        ''')

    # --- Topics Section ---
    results_section, topics_html, new_file_btn = render_topics_section()

    # --- Wire Events ---
    file_input.change(
        fn=process_file,
        inputs=[file_input],
        outputs=[upload_section, processing_section, results_section, topics_html]
    )
    new_file_btn.click(
        fn=reset_interface,
        inputs=[],
        outputs=[upload_section, processing_section, results_section, topics_html]
    )

    return upload_section, processing_section, results_section
