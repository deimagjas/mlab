#!/usr/bin/env python
"""Run the converted MLX model for inference."""

from mlx_lm import load, generate

MODEL_PATH = "./Devstral-Small-2-24B-Instruct-2512-mlx"


def run_inference(prompt: str = "Hello! How can I help you today?"):
    """Load model and generate response."""
    print(f"Loading model from: {MODEL_PATH}")
    model, tokenizer = load(MODEL_PATH)

    print("Generating response...")
    response = generate(model, tokenizer, prompt=prompt, max_tokens=512, verbose=True)

    return response


if __name__ == "__main__":
    run_inference()
