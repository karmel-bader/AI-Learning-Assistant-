import gradio as gr
from .models import Topic
import os
import json


def render_topics(topics: list[Topic]) -> str:
    """Return HTML cards for topics with Quick Summary and Full Explanation buttons."""
    html = '<div class="cards-container">'
    for idx, topic in enumerate(topics):
        html += f"""
        <div class="card" id="card-{idx}">
            <h2 id="title-{idx}">{topic.title}</h2>
            <p id="desc-{idx}"></p>
            <button class="summary-btn" id="summary-btn-{idx}"
                onclick="
                    document.getElementById('desc-{idx}').innerText = '{topic.summary}';
                    document.getElementById('title-{idx}').innerText = 'Summary of {topic.title}';
                ">
                Quick Summary
            </button>
            <button class="full-btn" id="full-btn-{idx}"
                onclick="
                    document.getElementById('desc-{idx}').innerText = '{topic.explain}';
                    document.getElementById('title-{idx}').innerText = 'Explain of {topic.title}';
                ">
                Full Explanation
            </button>
        </div>
        """
    html += "</div>"
    return html


def render_topics_section(topics: list[Topic] = None):
    """
    Render a Gradio column containing the topics section (hidden by default).
    If no topics are provided, it uses an empty list.
    """
    if topics is None:
        topics = []

    with gr.Column(visible=False, elem_id="results-section") as results_section:
        gr.HTML(
            """
            <section class="hero">
              <div class="badge">AI-Academic Assistant</div>
              <h1>Extracted <span class="gradient-text">Topics</span></h1>
              <p>Explore topics extracted from your course materials</p>
            </section>
            """
        )
        topics_html = gr.HTML(render_topics(topics))
        new_file_btn = gr.Button(
            "Upload Another File",
            variant="secondary",
            elem_id="new-file-btn")

    return results_section, topics_html, new_file_btn


def save_processor_output(result, folder="processor_output"):
    """Save processed result to a JSON file and return the path to used it in explain."""
    os.makedirs(folder, exist_ok=True)
    uid = str(hash(json.dumps(result, sort_keys=True)))[:8]
    out_path = os.path.join(folder, f"result_{uid}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    return out_path
