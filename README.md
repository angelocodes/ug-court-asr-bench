# CourtASR-Bench

A benchmark for evaluating Automatic Speech Recognition (ASR) models on courtroom speech transcription, focusing on Ugandan English and real-world court acoustics.

## Dataset

The benchmark uses the [Court ASR Dataset](https://huggingface.co/datasets/angelo/court-asr-bench) hosted on Hugging Face, containing audio recordings from Ugandan courts with corresponding transcripts.

**Features:**
- Real courtroom audio conditions
- Multiple speakers, overlapping speech, legal jargon
- Ugandan English accents
- Audio and text columns

## Installation

Clone this repository and install dependencies:

```bash
git clone https://github.com/yourusername/court-asr-bench.git
cd court-asr-bench
pip install -r requirements.txt
```

## Usage

### Basic Evaluation

```python
from evaluate import evaluate_model
from your_asr_model import ASRModel

model = ASRModel()
results = evaluate_model(model)
print(f"WER: {results['WER']:.2%}")
print(f"CER: {results['CER']:.2%}")
```

Your ASR model should have a `transcribe(audio_array)` method that returns the transcribed text.

### Custom Dataset

```python
results = evaluate_model(model, dataset_name="your/dataset", split="validation")
```

## Metrics

- **WER (Word Error Rate)**: Standard metric for ASR evaluation
- **CER (Character Error Rate)**: Character-level accuracy

Future versions will include:
- Legal Term Accuracy
- Speaker Attribution Error
- Overlap Robustness Score

## Normalization

Transcripts are normalized before evaluation:
- Lowercasing
- Punctuation removal
- Whitespace normalization

See `normalize.py` for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Submit a pull request

## Citation

If you use this benchmark in your research, please cite:

```
@misc{court-asr-bench,
  title={CourtASR-Bench: Courtroom Speech Recognition Benchmark},
  author={Your Name},
  year={2024},
  publisher={GitHub},
  url={https://github.com/yourusername/court-asr-bench}
}
```

## License

MIT License
