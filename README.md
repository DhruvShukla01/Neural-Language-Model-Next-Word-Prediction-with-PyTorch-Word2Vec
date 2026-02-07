# Neural Language Model: Next-Word Prediction with PyTorch & Word2Vec

This project implements a neural language model from scratch using PyTorch. It leverages pre-trained Word2Vec embeddings to capture semantic relationships between words and trains a custom neural network architecture to predict the next word in a sequence.

## Key Technical Highlights

- **Custom Neural Architecture:** Designed and implemented a feed-forward neural network for language modeling using PyTorch.
- **Word Embeddings:** Integrated 100-dimensional Word2Vec embeddings to represent linguistic context and capture semantic meaning.
- **Model Evaluation:** Implemented perplexity and "bits of surprise" metrics to quantitatively assess model performance on held-out test data.
- **Text Generation:** Developed a sampling strategy to generate coherent, syntactically aware text sequences from the trained model.

## Project Structure

- `final_language_model.ipynb`: The main notebook containing the model training, evaluation, and generation logic.
- `vec.txt`: Pre-trained word embeddings (not included in repo due to size).
- `sentences_train` / `sentences_test`: Training and test datasets.

## Setup & Usage

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-dir>
    ```
2.  **Install dependencies:**
    ```bash
    pip install torch numpy scikit-learn tqdm matplotlib
    ```
3.  **Run the Notebook:**
    Launch Jupyter Notebook and open `final_language_model.ipynb` to explore the model and results.
