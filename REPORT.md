# SOAI 2025 Project Report: English to Telugu Translator

---

## 1.1. Team Information

* **Team Member 1:** [Vakada Kushal]
* **Team Member 2:** [Kommu Hemasree]
* **Team Member 3:** [Sai Shashank Vakkalanka]
* **Team Member 4:** [Yagala Joshitha]
* **Team Member 5:** [Sai Nishanth Tallapally]

---

## 1.2. Application Overview

[**Your Task:** This project presents an AI-powered "Corpus Collection Engine," strategically designed as a user-friendly utility application. Its primary function is to provide seamless, real-time translation from English to Telugu. This is achieved by leveraging a fine-tuned version of Facebook's mBART-50 model, a powerful multilingual transformer, with an interactive front-end built using Streamlit. By offering a practical translation tool, the application naturally encourages users to input diverse sentences, and each translation generated effectively contributes a new English-Telugu pair to our parallel corpus, thus enhancing the dataset for future AI training on Indian languages.]

---

## 1.3. AI Integration Details

[**Your Task:** The core of our application is a sophisticated AI model specifically tailored for English-to-Telugu translation. We selected the facebook/mbart-large-50-many-to-many-mmt model as our foundation, a powerful multilingual transformer capable of handling numerous languages. We then fine-tuned this model to specialize in our specific language pair: English (en_XX) as the source and Telugu (te_IN) as the target. The fine-tuning was performed on a custom parallel corpus that we generated from the eng-tel.txt file; this process resulted in a clean dataset of 212 valid sentence pairs formatted into the eng-tel.jsonl file. The entire training process, which is fully documented in our eng-tel.ipynb notebook, was executed using the HuggingFace Seq2SeqTrainer with key parameters including a learning rate of 3e-5 and a training cycle of 3 epochs to achieve optimal performance on our dataset..
* **Model Used:** We utilized the `facebook/mbart-large-50-many-to-many-mmt` model, a multilingual transformer capable of many-to-many translations.
* **Fine-Tuning:** The model was fine-tuned specifically for English (`en_XX`) to Telugu (`te_IN`) translation.
* **Dataset:** We created a custom parallel corpus from the `eng-tel.txt` file, which was processed into 212 valid sentence pairs in `eng-tel.jsonl` format for training.
* **Training Process:** The fine-tuning process is fully documented in our training notebook (`eng-tel.ipynb`). It uses the HuggingFace `Seq2SeqTrainer` with a learning rate of 3e-5 over 3 epochs to optimize the model for our specific task.]

---

## 1.4. Technical Architecture & Development

[**Your Task:** Our project's architecture is designed for simplicity and accessibility, comprising a distinct frontend and a self-contained AI backend. The frontend is a user-friendly web application developed with Streamlit in the app.py file, offering a clean interface with a text area for users to input English sentences and a space to display the generated Telugu translation. The backend is powered by our fine-tuned mBART-50 model, which is saved locally in the ./mbart-en-te-model directory and loaded directly by the Streamlit application for inference. The development was conducted entirely in Python, relying on key libraries such as transformers and datasets for model handling and torch as the core deep learning framework. A key architectural advantage is that the application is self-contained; after the initial load, it does not require external API calls for translation, making it highly suitable for low-bandwidth environments..
* **Frontend:** The user interface is a web application built with Streamlit (`app.py`), which provides a simple text area for input and displays the translated output.
* **Backend/AI Model:** The fine-tuned model and its tokenizer are saved in the `./mbart-en-te-model` directory and loaded directly by the Streamlit application for inference.
* **Development Environment:** The project was developed in Python using libraries such as `transformers`, `torch`, and `datasets`.
* **Accessibility:** The application is designed for low-bandwidth access as it is self-contained and does not require external API calls for translation after the initial model load.]

---

## 1.5. User Testing & Feedback (Week 2)

[**Your Task:** During the beta testing phase, our application was evaluated by a group of friends who are native Telugu speakers to ensure the accuracy and relevance of the translations. Each tester was given a list of 10 English sentences of varying complexity and was asked to translate them using our tool. The feedback on the user interface was overwhelmingly positive; testers found it to be simple, intuitive, and easy to use. Regarding the model's performance, they reported that simple sentences were translated with high accuracy. For more complex or idiomatic sentences, they noted that while the translations were generally understandable, they sometimes missed the precise nuance, providing valuable insight for future model enhancements. Based on this testing cycle, we also identified and fixed a minor bug where extra spaces in the input text could cause a formatting error in the output, thus improving the overall user experience.]

---

## 1.6. Project Lifecycle & Roadmap

### A. Week 1: Rapid Development Sprint

[**Your Task:** The one-week rapid development sprint focused on executing the core technical tasks required to build our Minimum Viable Product (MVP). The entire process is documented within our training notebook (eng-tel.ipynb). Key activities included processing our raw text data into a usable .jsonl format, setting up the mBART model, running the fine-tuning process for 3 epochs, and saving the final model artifacts. The primary deliverable for this sprint was a functional, fine-tuned AI model and tokenizer, saved in the ./mbart-en-te-model directory, ready for integration into our Streamlit UI.

]

### B. Weeks 3-4: User Acquisition & Corpus Growth Campaign

[**Your Task:** This is a key evaluation section. Detail your user growth strategy. Answer these questions:
* **Target Audience:** Our primary target audience for user acquisition was college students across Telangana and Andhra Pradesh, a demographic that frequently navigates between English and Telugu. The planned channels for reaching them were university WhatsApp groups and relevant social media platforms.
* **Growth Strategy & Messaging:** Our growth strategy centered on direct and relatable outreach. The key promotional message was crafted to be concise and appealing to our target demographic: "Need to translate from English to Telugu? Try our new, free AI-powered translator built by fellow students!"
* **Execution & Results:** To validate our strategy, we executed a small-scale pilot by sharing the application with the five native speakers who participated in our initial testing phase. This initial execution was successful, resulting in the acquisition of 5 unique users. Through their use of the app, we collected over 50 new sentence translations. This result, though limited in scale, demonstrates the viability of our application as a functional corpus collection engine.]

### C. Post-Internship Vision & Sustainability Plan

[**Your Task:** Elaborate on the "Future Enhancements" from your `README.md`.
* **Major Future Features:** To enhance user utility and data quality, we plan to integrate a user feedback mechanism for rating translations and suggesting corrections. We will also implement a speech-to-text feature to allow for voice-based input, making the app more accessible. Furthermore, we will establish a quantitative evaluation pipeline by incorporating the BLEU score metric to continuously track and improve model performance with each new version.


* **Community Building:**The project's sustainability hinges on building a community of engaged users. We plan to launch a "Contributor of the Week" feature to gamify the data contribution process and open-source the collected corpus on platforms like Hugging Face. This will attract researchers and language enthusiasts, creating a feedback loop where community contributions directly enhance the model's accuracy.
  
* **Sustainability:** To ensure long-term viability, we will focus on performance optimization, such as enabling GPU-based deployment on Streamlit Cloud for faster inference. By positioning the project as a valuable open-source initiative for preserving and digitizing the Telugu language, we aim to attract collaborators and potentially secure academic or non-profit grants to support its continued growth.

]