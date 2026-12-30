# Hinglish Coding Assistant

A Python 3.10+ terminal tutor for short Roman Hindi and English requests.

## Try offline

From this folder run

```sh
python assistant.py "bhai list se duplicates hata"
python -m unittest -v
```

The offline baseline matches keywords to five Python snippets for string reversal, order-preserving deduplication, palindrome checks, frequency counts and ascending sorting. It can misread complex requests. No model training or network access is needed.

## Optional Adaption mode

Install the SDK with `python -m pip install adaption`. Configure `ADAPTION_API_KEY` privately in your environment. Never commit the key. See the [Adaption quickstart](https://docs.adaptionlabs.ai/inference-stacks/quickstart/).

```sh
python assistant.py --online "Python me binary search samjha aur test bhi de"
```

Online mode sends the prompt to Adaption and may consume credits. Check pricing first. There is no automatic spending cap. Keep secrets out of prompts. Review generated code before running it.

## Experiment log

- v0.1 covers 14 routing checks and six assertions on the bundled snippets. The SDK is mocked for testing.
- Next experiment: compare the baseline and hosted model on unseen prompts, recording correct solutions, clarification requests and credits spent. Keep evaluation prompts separate from training data.
