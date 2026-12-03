Lab 4: Fine Tuning a Language Model

Module:  PUSL 3205 Large Language Models and Generative AI

1. Objective

The objective of this lab is to understand how a language model can be trained using a small dataset to improve its responses for a specific topic.

2. Tools and Technologies Used

Python, PyTorch, Hugging Face, Transformers, PEFT, LoRA and TRL.

3. Tasks and Implementation

Selected the SmolLM2 360M instruction model for the experiment.

Created a dataset containing questions and answers about computer shop services and technical support.

The dataset was prepared and divided into training and validation data.

Used LoRA to train a small number of model parameters instead of training the entire model.

Used SFTTrainer to perform the training on the CPU.

After training, the original model and the trained model were tested using the same questions.

4. Results and Evidence

The model was loaded successfully, and the LoRA adapter was configured.

The training experiment was completed, and the trained adapter was saved.

The responses from both models were compared and saved in the results folder.

Training information was also saved for reviewing the experiment.

5. Observations and Challenges

Training a language model requires computing resources.

Since a suitable GPU was not available, the experiment was performed using the CPU.

I learned that LoRA reduces the number of parameters that need to be trained.

I also understood that a small dataset and a limited number of training steps may not produce a major improvement in the model's answers.

6. Learning Outcomes

Through this lab, I learned how to load a language model, prepare training data, configure LoRA, train a model and compare its responses.

7. Conclusion

This lab helped me understand how language models can be adapted to a specific topic using fine tuning without training the entire model from the beginning.
