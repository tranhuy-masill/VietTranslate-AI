
import time

from ai_engine.model_loader import load_model


class TranslationEngine:

    def __init__(self):

        self.tokenizer, self.model, self.device = load_model()

        self.model_name = (
            "MarianMT SwitchOut p=0.02 - CTranslate2"
        )

    def translate(
        self,
        text: str,
        beam_size: int = 4,
        max_new_tokens: int = 128
    ) -> dict:

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Input text cannot be empty.")

        if not 1 <= beam_size <= 8:
            raise ValueError("Beam size must be between 1 and 8.")

        if not 1 <= max_new_tokens <= 256:
            raise ValueError("Invalid max_new_tokens.")

        text = text.strip()

        start_time = time.perf_counter()

        # Step 1: Tokenization
        input_ids = self.tokenizer.encode(
            text,
            add_special_tokens=True,
            truncation=False
        )

        input_tokens = len(input_ids)

        if input_tokens > 128:
            raise ValueError(
                "Input exceeds 128 tokens. "
                "Please split the text into shorter sentences."
            )

        source_tokens = self.tokenizer.convert_ids_to_tokens(
            input_ids
        )

        # Step 2: Translation with CTranslate2
        results = self.model.translate_batch(
            [source_tokens],
            beam_size=beam_size,
            max_input_length=128,
            max_decoding_length=max_new_tokens,
            length_penalty=1.0
        )

        # Step 3: Decoding
        target_tokens = results[0].hypotheses[0]

        output_ids = self.tokenizer.convert_tokens_to_ids(
            target_tokens
        )

        translated_text = self.tokenizer.decode(
            output_ids,
            skip_special_tokens=True
        )

        latency = (
            time.perf_counter() - start_time
        ) * 1000

        # Step 4: Return result
        return {
            "source_text": text,
            "translated_text": translated_text,
            "source_language": "en",
            "target_language": "vi",
            "model": self.model_name,
            "beam_size": beam_size,
            "input_tokens": input_tokens,
            "output_tokens": len(target_tokens),
            "latency_ms": round(latency, 2),
            "device": str(self.device)
        }
