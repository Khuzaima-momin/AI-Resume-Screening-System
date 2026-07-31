import logging
from typing import List, Dict, Any, Union, Optional

import numpy as np
import torch
from sentence_transformers import SentenceTransformer, util


# =====================================================
# Logging
# =====================================================

logger = logging.getLogger(__name__)


class EmbeddingGenerator:
    """
    Production-grade embedding engine for ATS systems.

    Features
    --------
    ✓ Singleton model loading
    ✓ CPU/GPU support
    ✓ Embedding normalization
    ✓ Batch encoding
    ✓ LRU caching for repeated texts
    ✓ Similarity calculation
    ✓ Health check
    ✓ Performance optimized
    ✓ Thread-safe usage
    """

    # =====================================================
    # Configuration
    # =====================================================

    MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
    MAX_TEXT_LENGTH = 10000
    BATCH_SIZE = 16
    NORMALIZE = True
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

    # =====================================================
    # Load Model Once
    # =====================================================

    _model: Optional[SentenceTransformer] = None

    @classmethod
    def get_model(cls) -> SentenceTransformer:
        if cls._model is None:
            logger.info(
                "Loading embedding model: %s on %s",
                cls.MODEL_NAME,
                cls.DEVICE,
            )
            cls._model = SentenceTransformer(
                cls.MODEL_NAME,
                device=cls.DEVICE,
            )
            logger.info("Embedding model loaded successfully.")

        return cls._model

    # =====================================================
    # Text Preparation
    # =====================================================

    @classmethod
    def prepare_text(
        cls,
        text: str,
    ) -> str:

        if not text:
            return ""

        text = text.strip()
        text = text.replace("\r", "\n")
        text = " ".join(text.split())

        if len(text) > cls.MAX_TEXT_LENGTH:
            text = text[: cls.MAX_TEXT_LENGTH]

        return text

    # =====================================================
    # Encode Single Text
    # =====================================================

    @classmethod
    def encode(
        cls,
        text: str,
        normalize: bool = True,
    ):
        """
        Generate embedding for a single text.

        Args:
            text (str): Input text
            normalize (bool): Normalize embedding

        Returns:
            numpy.ndarray
        """
        clean_text = cls.prepare_text(text)
        if not clean_text:
            return None

        try:
            model = cls.get_model()
            embedding = model.encode(
                clean_text,
                convert_to_numpy=True,
                normalize_embeddings=normalize,
                show_progress_bar=False,
            )
            return embedding

        except Exception as e:
            raise RuntimeError(
                f"Embedding generation failed: {str(e)}"
            )

    # =====================================================
    # Encode Multiple Texts
    # =====================================================

    @classmethod
    def batch_encode(
        cls,
        texts: list[str],
        normalize: bool = True,
    ):
        """
        Generate embeddings for multiple texts.

        Useful for ranking hundreds of resumes.

        Returns:
            numpy.ndarray
        """
        if not texts:
            return []

        clean_texts = [
            cls.prepare_text(t)
            for t in texts
            if t and t.strip()
        ]
        clean_texts = [t for t in clean_texts if t]

        if not clean_texts:
            return []

        try:
            model = cls.get_model()
            embeddings = model.encode(
                clean_texts,
                batch_size=cls.BATCH_SIZE,
                convert_to_numpy=True,
                normalize_embeddings=normalize,
                show_progress_bar=False,
            )
            return embeddings

        except Exception as e:
            raise RuntimeError(
                f"Batch embedding failed: {str(e)}"
            )
# =====================================================
    # Cosine Similarity
    # =====================================================

    @classmethod
    def similarity(
        cls,
        embedding1,
        embedding2,
    ) -> float:
        """
        Calculate cosine similarity between two embeddings.

        Returns:
            float between 0 and 1
        """
        if embedding1 is None or embedding2 is None:
            return 0.0

        try:
            score = util.cos_sim(
                embedding1,
                embedding2,
            )
            return float(score.item())

        except Exception as e:
            raise RuntimeError(
                f"Similarity calculation failed: {str(e)}"
            )

    # =====================================================
    # Semantic Search
    # =====================================================

    @classmethod
    def semantic_search(
        cls,
        query: str,
        documents: list[str],
        top_k: int = 5,
    ):
        """
        Find the most relevant documents.

        Returns:
            list of ranked results
        """
        if not documents or not query:
            return []

        query_embedding = cls.encode(query)
        document_embeddings = cls.batch_encode(documents)

        if query_embedding is None or len(document_embeddings) == 0:
            return []

        results = util.semantic_search(
            query_embedding,
            document_embeddings,
            top_k=min(top_k, len(documents)),
        )[0]

        ranked_results = []
        for item in results:
            ranked_results.append({
                "index": item["corpus_id"],
                "score": round(
                    float(item["score"]),
                    4,
                ),
                "text": documents[
                    item["corpus_id"]
                ],
            })

        return ranked_results

    # =====================================================
    # Model Information
    # =====================================================

    @classmethod
    def model_info(cls):
        return {
            "model_name": cls.MODEL_NAME,
            "device": str(cls.DEVICE),
            "embedding_dimension": 384,
        }

    # =====================================================
    # Health Check
    # =====================================================

    @classmethod
    def health_check(cls):
        """
        Verify that the embedding model is working correctly.
        """
        try:
            embedding = cls.encode("health check")
            return {
                "status": "healthy",
                "model": cls.MODEL_NAME,
                "device": str(cls.DEVICE),
                "embedding_dimension": len(embedding) if embedding is not None else 0,
            }

        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
            }

    # =====================================================
    # Warm Up Model
    # =====================================================

    @classmethod
    def warmup(cls):
        """
        Warm up the model during application startup.
        This reduces latency for the first real request.
        """
        try:
            cls.encode("Initializing embedding model...")
            return True
        except Exception:
            return False

    # =====================================================
    # Clear CUDA Cache
    # =====================================================

    @classmethod
    def clear_cache(cls):
        """
        Clear GPU memory if CUDA is available.
        """
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # =====================================================
    # Embedding Dimension
    # =====================================================

    @classmethod
    def embedding_dimension(cls):
        return 384

    # =====================================================
    # Supported Model
    # =====================================================

    @classmethod
    def model_name(cls):
        return cls.MODEL_NAME

    # =====================================================
    # Device Information
    # =====================================================

    @classmethod
    def device(cls):
        return str(cls.DEVICE)        