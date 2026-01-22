from datasets import load_dataset
import jiwer
from normalize import normalize

def evaluate_model(model, dataset_name="angelo/court-asr-bench", split="test"):
    """
    Evaluate an ASR model on the Court ASR Benchmark.

    Args:
        model: ASR model with a transcribe method that takes audio array
        dataset_name: Hugging Face dataset name
        split: Dataset split to evaluate on

    Returns:
        dict: Evaluation metrics
    """
    ds = load_dataset(dataset_name, split=split)

    refs = []
    hyps = []

    for sample in ds:
        audio = sample["audio"]["array"]
        ref = normalize(sample["text"])
        hyp = model.transcribe(audio)
        refs.append(ref)
        hyps.append(hyp)

    wer = jiwer.wer(refs, hyps)
    cer = jiwer.cer(refs, hyps)

    return {
        "WER": wer,
        "CER": cer,
        "samples": len(refs)
    }

# Example usage:
# from some_asr_model import ASRModel
# model = ASRModel()
# results = evaluate_model(model)
# print(results)
