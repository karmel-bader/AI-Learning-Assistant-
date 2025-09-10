"""
Logic module for the Home tab of the AI Academic Assistant.

This module contains functions that handle:
- Processing uploaded files and extracting topics.
- Updating the UI sections dynamically using Gradio.
- Resetting the interface to its initial state.
"""

import time
from interface.tabs.generate_topics.processors import FileProcessor
from interface.tabs.generate_topics.topics import render_topics, save_processor_output, Topic
import gradio as gr

processor = FileProcessor()

def process_file(file):
    """Process the uploaded file, extract topics, and yield UI updates."""
    if not file:
        yield [
            gr.update(visible=True),
            gr.update(visible=False),
            gr.update(visible=False),
            ""
        ]

        return

    yield [
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
        ""
    ]
    time.sleep(2)

    result = processor.process_file(file)
    save_processor_output(result)

    if "error" in result:
        yield [
            gr.update(visible=True),
            gr.update(visible=False),
            gr.update(visible=False),
            f"# Error: {result['error']}"
        ]  
        return
    
    topics_data = result.get("topics", {}).get("topics", [])
    topic_objs = [
        Topic(
            title=t.get("content", t.get("title", "Untitled Topic")),
            description=t.get("paragraph", t.get("description", "No description.")),
            summary=t.get("summary", "Summary not available."),
            explain=t.get("explain", "Explanation not available.")
        ) if isinstance(t, dict) else t
        for t in topics_data
    ]

    topics_html_content = render_topics(topic_objs)
    yield [
        gr.update(visible=False),
        gr.update(visible=False),
        gr.update(visible=True),
        topics_html_content
    ]

def reset_interface():
    """Reset the UI sections to their initial state."""
    return [
        gr.update(visible=True),
        gr.update(visible=False),
        gr.update(visible=False),
        ""
    ]
