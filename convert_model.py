#!/usr/bin/env python
"""Convert Mistral Devstral model to MLX format for Apple Silicon."""

from mlx_lm import convert

# Model configuration
HF_MODEL = "mistralai/Devstral-Small-2-24B-Instruct-2512"
MLX_OUTPUT_PATH = "./Devstral-Small-2-24B-Instruct-2512-mlx"
HF_UPLOAD_REPO = "mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit"


def convert_model():
    """Convert the Hugging Face model to MLX format with quantization."""
    print(f"Converting {HF_MODEL} to MLX format...")
    print(f"Output path: {MLX_OUTPUT_PATH}")

    convert(
        HF_MODEL,
        quantize=True,
        mlx_path=MLX_OUTPUT_PATH
    )

    print(f"✅ Conversion complete! Model saved to: {MLX_OUTPUT_PATH}")


if __name__ == "__main__":
    convert_model()
