from sentence_transformers import SentenceTransformer

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")


class EmbeddingGenerator:
    """
    Generates sentence embeddings for resumes and job descriptions.
    """

    @staticmethod
    def encode(text: str):
        if not text:
            return None

        embedding = model.encode(text)

        return embedding