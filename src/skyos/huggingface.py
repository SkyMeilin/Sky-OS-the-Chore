"""Explicit, metadata-only Hugging Face model lookup."""

from __future__ import annotations

import os
from typing import Any


def model_metadata(model_id: str) -> dict[str, Any]:
    """Fetch public model metadata; never return a token or full model card."""
    normalized_id = model_id.strip()
    if not normalized_id or len(normalized_id) > 200 or "\n" in normalized_id:
        raise ValueError("model_id must be a non-empty Hugging Face model identifier")

    try:
        from huggingface_hub import HfApi
    except ImportError as error:
        raise RuntimeError("Install project dependencies to use Hugging Face") from error

    api = HfApi(token=os.environ.get("HF_TOKEN") or None)
    info = api.model_info(normalized_id, timeout=10)
    return {
        "model_id": info.id,
        "pipeline_tag": info.pipeline_tag,
        "private": info.private,
        "downloads": info.downloads,
        "likes": info.likes,
    }
