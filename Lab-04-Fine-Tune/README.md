## Results and Observations

### Model Configuration

- **Base Model:** HuggingFaceTB/SmolLM2-360M-Instruct
- **Fine-Tuning Method:** LoRA (Low-Rank Adaptation)
- **Hardware:** Intel integrated graphics, CPU-only PyTorch
- **Training Domain:** Computer shop customer support
- **Dataset:** 43 example question-and-answer pairs, subject to the final validated count
- **LoRA Configuration:** Rank 4, Alpha 8, Dropout 0.05
- **Training:** One initial test step followed by a 10-step experiment


### Observations

The original model was able to generate general laptop troubleshooting advice before fine-tuning. However, its responses were not always specifically tailored to the computer-shop support scenario.

LoRA was used to train a small number of additional parameters without updating the entire language model.

After fine-tuning, the model was evaluated against its original version. The comparison results are available in `results/model_comparison.csv`.

**Observed difference:** 

The small training dataset and limited number of training steps mean that the experiment cannot establish a significant improvement in overall model performance.

Challenges

- Fine-tuning was performed on a CPU because a CUDA-compatible GPU was not available to the installed PyTorch environment.
- Model training and inference were relatively resource-intensive.
- The small dataset limited the amount of domain-specific information available for training.

Learning Outcomes

Through this practical, I learned how to:

1. Load and test an instruction-tuned language model.
2. Prepare a domain-specific question-and-answer dataset.
3. Configure LoRA adapters using the PEFT library.
4. Fine-tune a language model using SFTTrainer.
5. Compare original and fine-tuned responses.
6. Record training measurements and save model adapters.

AI Assistance Disclosure

AI assistance was used for code guidance, troubleshooting, and documentation support. Model execution, experimental outputs, and observations should reflect the work actually completed.