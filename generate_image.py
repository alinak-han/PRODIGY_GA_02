import torch
from diffusers import StableDiffusionPipeline

def generate_image(prompt: str, output_path: str = "output.png"):
    #Detect hardware:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    torch_dtype = torch.float16 if device == "cuda" else torch.float32

    print(f"Using device:{device}")
    print("Loading Stable Diffusion model...")

    #load pre trained stable diffusion v1.5
    model_id = "runwayml/stable-diffusion-v1-5"

    pipe = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch_dtype
    )
    pipe = pipe.to(device)
    
    print(f"\nGenerating image for prompt: '{prompt}")

    result = pipe(prompt)
    image = result.images[0]
    
    image.save(output_path)
    print(f"Success! Generated image saved to: {output_path}")

if __name__ == "__main__":
    user_prompt  = input("Enter a text prompt to generate an image: ")
    if not user_prompt.strip():
        user_prompt = "A serene futuristic city at sunset, digital art"

    generate_image(user_prompt)
