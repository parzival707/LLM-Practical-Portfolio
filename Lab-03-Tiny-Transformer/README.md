# Lab 03 — Developing a Tiny Transformer Language Model

**Module:** PUSL3205 — Large Language Models and Generative AI  
**Source:** Lecturer's Lab Sheet 3; [`roneneldan/TinyStories`](https://huggingface.co/datasets/roneneldan/TinyStories)

## Objective
Explore story samples, build and train a small character-level Transformer for next-token prediction, evaluate validation loss and perplexity, generate stories, experiment with an architectural setting, and save trained model parameters.

## Local Windows folder
`C:\Users\rocke\OneDrive\Documents\LLM Module\Lab-03-Tiny-Transformer`

## How to run in Antigravity
1. Extract this folder in `C:\Users\rocke\OneDrive\Documents\LLM Module\`.
2. Open the notebook at `notebooks/Lab-03-Tiny-Transformer.ipynb`.
3. Select a working Python kernel in Antigravity.
4. Install the libraries in the selected Python environment:
   ```python
   %pip install torch datasets matplotlib ipykernel
   ```
5. Run the notebook cells **from the top in order**. Internet is needed for the first sample download.
6. The notebook creates local `data/`, `results/`, and `models/` directories.
7. Add screenshots or an exported result screenshot to `screenshots/` after you run the cells.

## Lab tasks covered in the notebook
1. TinyStories dataset loading and exploration.
2. Character-level preprocessing and tokenization.
3. Next-token input/target sequences.
4. Transformer with token/position embeddings, causal multi-head attention, FFN, residuals, LayerNorm.
5. Cross-entropy loss and AdamW optimizer.
6. Training loop and weight updates.
7. Training vs validation loss plot.
8. Validation loss and perplexity.
9. Autoregressive story generation.
10. Comparison: two vs four attention heads.
11. Model checkpoint saving.

## Results and evidence — fill in after running
- Training loss: _Not run yet_
- Validation loss: _Not run yet_
- Perplexity: _Not run yet_
- Generated text: _Not run yet_
- 2-head vs 4-head experiment: _Not run yet_
- Screenshots: _Not added yet_

The notebook saves real outputs in `results/` (e.g., `loss_curve.png`, `evaluation.json`, `generated_story.txt`, and `experiment_comparison.json`). **Do not present the template as completed experimentation without running it.**

## Observations and challenges — student to complete
Record actual observations, errors encountered, whether the loss decreased, and what changed when using four attention heads.

## Learning outcomes
Explain character-level tokenization, causal self-attention, next-token cross-entropy training, backpropagation, residuals and layer normalization, validation perplexity and text generation.

## Tools and sources
- Python; PyTorch; Hugging Face Datasets; Matplotlib
- TinyStories dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- PyTorch MultiheadAttention: https://docs.pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html

## Academic integrity
This starter implementation and documentation were prepared with AI assistance. Review and acknowledge assistance as required by the assessment rules. Do not claim unperformed experiments or invented results.
