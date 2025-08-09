from transformers import MBartForConditionalGeneration, MBart50TokenizerFast
import os

# The name of the base model from Hugging Face
model_name = "facebook/mbart-large-50-many-to-many-mmt"

# The local directory where you will save the files
output_dir = "./mbart-en-te-model"

print(f"Downloading base model '{model_name}'...")

# Load the base model and tokenizer from the Hub
model = MBartForConditionalGeneration.from_pretrained(model_name)
tokenizer = MBart50TokenizerFast.from_pretrained(model_name)

print("Download complete. Saving model files to disk...")

# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Save the model and tokenizer to the specified directory
# The key change is adding safe_serialization=False
model.save_pretrained(output_dir, safe_serialization=False)
tokenizer.save_pretrained(output_dir)

print(f"SUCCESS: Model and tokenizer saved to '{output_dir}'.")
print(f"You should now have a 'pytorch_model.bin' file inside that folder.")