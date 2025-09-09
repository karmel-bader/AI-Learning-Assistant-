from app.utils.file_handler import process_uploaded_file
from app.utils.text_cleaner import FilteringAndCleaning
from app.utils.topics_extraction import extract_topics


class FileProcessor:
    """Process uploaded files and extract topics."""

    def process_file(self, file):
        """Process an uploaded file, clean its content, and extract topics."""
        if not file:
            return {"error": "No file provided"}

        filename = getattr(file, "name", str(file))
        file_type = filename.split(
            '.')[-1].lower() if '.' in filename else "unknown"

        if file_type not in ("pdf", "pptx"):
            return {
                "error": f"Unsupported file type: {file_type}. Please upload a PDF or PPTX."}

        try:
            doc_info = process_uploaded_file(file.name)

            if not doc_info.get("json_data"):
                return {"error": "No JSON data generated from document."}

            # Clean text
            cleaner = FilteringAndCleaning(doc_info["json_data"])
            cleaned = cleaner.clean_and_save()

            # Extract topics
            topics = extract_topics(cleaned)

            return {
                "topics": topics,
                "figures": doc_info.get("figures", {}),
                "pdf_path": doc_info.get("pdf_path"),
                "file_type": file_type
            }

        except Exception as e:
            return {"error": str(e)}
