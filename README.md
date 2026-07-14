# Stable Diffusion Image Generator (PRODIGY_GA_02)

A simple Python-based Text-to-Image generator powered by Hugging Face's `diffusers` library and the pre-trained **Stable Diffusion v1.5** model.


## Features

* **Hardware Auto-Detection:** Automatically utilizes CUDA (NVIDIA GPU) with FP16 precision if available; defaults to CPU with FP32 precision otherwise.
* **Interactive Prompting:** Accepts user input via terminal and supports default fallback prompts.
* **Open Source Model:** Uses `runwayml/stable-diffusion-v1-5` for high-quality image generation.

---

## Repository Structure

```text
PRODIGY_GA_02/
 generate_image.py    # Main Python script for image generation
 output.png           # Sample output generated image
 requirements.txt     # Required Python libraries
 README.md            # Project documentation