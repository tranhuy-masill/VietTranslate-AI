
import time
import ctranslate2

from pathlib import Path
from functools import lru_cache
from transformers import MarianTokenizer


MODEL_DIR = (
    Path(__file__).resolve().parent
    / "models"
    / "CT2_FP16"
)

DEVICE = "cpu"
COMPUTE_TYPE = "float32"


@lru_cache(maxsize=1)
def load_model():

    print("=" * 50)
    print("Loading MarianMT SwitchOut CT2 Model")
    print("=" * 50)

    if not MODEL_DIR.is_dir():
        raise FileNotFoundError(
            f"Model directory not found: {MODEL_DIR}"
        )

    start_time = time.perf_counter()

    tokenizer = MarianTokenizer.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True
    )

    model = ctranslate2.Translator(
        str(MODEL_DIR),
        device=DEVICE,
        compute_type=COMPUTE_TYPE
    )

    load_time = time.perf_counter() - start_time

    print(f"Model directory: {MODEL_DIR}")
    print(f"Device: {DEVICE}")
    print(f"Compute type: {COMPUTE_TYPE}")
    print(f"Loading time: {load_time:.2f}s")
    print("Model loaded successfully!")

    return tokenizer, model, DEVICE


if __name__ == "__main__":
    load_model()
