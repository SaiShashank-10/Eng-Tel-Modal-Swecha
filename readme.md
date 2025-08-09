# English to Telugu Neural Machine Translator

This project provides a simple web application for translating English text into Telugu. It uses a fine-tuned mBART-50 model deployed on Hugging Face Spaces with a Streamlit interface.

[![Hugging Face Spaces](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/SaiShashanky10/telugu-translator-final-version)

## 🚀 Features

- **Real-time Translation**: Quickly translate English text to Telugu.
- **Pre-trained Model**: Built on top of Facebook's powerful `facebook/mbart-large-50-many-to-many-mt` model.
- **Custom Fine-Tuning**: The model has been fine-tuned on a custom dataset for improved Telugu translation.
- **Easy-to-Use Interface**: Simple and intuitive web interface built with Streamlit.

## Screenshots

![Screenshot 1](https://via.placeholder.com/400x300.png?text=Screenshot+1)
![Screenshot 2](https://via.placeholder.com/400x300.png?text=Screenshot+2)

## ⚙️ How It Works

The application uses a two-step process:

1.  **Tokenization**: The input English text is converted into tokens using a `SentencePiece` model.
2.  **Translation**: These tokens are fed into the fine-tuned mBART model, which generates the corresponding Telugu translation.

The core of this project is the `SaiShashankv10/telugu-translator-final-version` model, which is hosted on the Huggeing Face Hub.

## 💻 How to Use the App

1.  Navigate to the deployed application on **[Hugging Face Spaces](https://huggingface.co/spaces/SaiShashanky10/telugu-translator-final-version)**.
2.  Enter the English text you want to translate in the input box.
3.  Click the "Translate" button.
4.  The Telugu translation will appear in the output box below.

## 🛠️ Local Setup and Installation

To run this application on your own machine, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone [https://huggingface.co/spaces/SaiShashanky10/telugu-translator-final-version](https://huggingface.co/spaces/SaiShashanky10/telugu-translator-final-version)
    cd telugu-translator-final-version
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit app:**
    ```bash
    streamlit run streamlit_app.py
    ```

The application should now be running and accessible in your web browser.


## 🛠️ Tools & Frameworks

| Tool           | Use                                  |
|----------------|--------------------------------------|
| `transformers` | mBART-50 model loading & training    |
| `datasets`     | Data preprocessing                   |
| `torch`          | PyTorch backend for model training  |
| `streamlit`      | UI frontend                          |
| `sentencepiece`  | Tokenizer support                   |

## 📈 Future Enhancements

- Add BLEU score evaluation on a held-out test set to quantify translation quality.
- Implement bidirectional translation (Telugu to English).
- Integrate text-to-speech for the Telugu output.

## 📜 License

This project is licensed under the [Apache License 2.0](LICENSE).

## 👨‍💻 Author

**Sai Shashank (Shash HB)** 📫 [LinkedIn](www.linkedin.com/in/vakkalanka-sai-shashank) | 🐙 [GitHub](https://github.com/SaiShashank-10)

