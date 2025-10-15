"""Generate images using Gemini's image generation capabilities."""
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import os
from typing import List, Optional
import config


class AdImageGenerator:
    """Generate ad image variations using Gemini."""

    def __init__(self):
        """Initialize the image generator with Gemini client."""
        config.validate_config()
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)

    def generate_image(
        self,
        prompt: str,
        reference_image: Optional[str] = None,
        aspect_ratio: str = config.DEFAULT_ASPECT_RATIO,
        output_path: Optional[str] = None
    ) -> dict:
        """
        Generate a single image using Gemini.

        Args:
            prompt: Text prompt for image generation
            reference_image: Optional path to reference image for editing
            aspect_ratio: Aspect ratio for output (e.g., "1:1", "16:9")
            output_path: Optional path to save the image

        Returns:
            dict with 'image' (PIL Image), 'path' (if saved), and 'text' (if any)
        """
        contents = [prompt]

        # Add reference image if provided (for editing mode)
        if reference_image:
            ref_image = Image.open(reference_image)
            contents.append(ref_image)

        # Generate the image
        # Note: Aspect ratio control may not be available in current API version
        # The model will default to appropriate size
        response = self.client.models.generate_content(
            model=config.IMAGE_GEN_MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                response_modalities=['Image']
            )
        )

        result = {
            'image': None,
            'text': None,
            'path': None
        }

        # Extract the generated content
        for part in response.candidates[0].content.parts:
            if part.text is not None:
                result['text'] = part.text
            elif part.inline_data is not None:
                image = Image.open(BytesIO(part.inline_data.data))
                result['image'] = image

                # Save if output path provided
                if output_path:
                    # Ensure directory exists
                    os.makedirs(os.path.dirname(output_path), exist_ok=True)
                    image.save(output_path)
                    result['path'] = output_path

        return result

    def generate_variations(
        self,
        variations: List[dict],
        reference_image: Optional[str] = None,
        aspect_ratio: str = config.DEFAULT_ASPECT_RATIO,
        output_prefix: str = "variation"
    ) -> List[dict]:
        """
        Generate multiple image variations.

        Args:
            variations: List of variation dicts from VariationGenerator
            reference_image: Optional reference image path
            aspect_ratio: Aspect ratio for all generated images
            output_prefix: Prefix for output filenames

        Returns:
            List of results, each containing image, path, and metadata
        """
        results = []

        for i, variation in enumerate(variations):
            variation_id = variation.get('variation_id', i + 1)
            output_filename = f"{output_prefix}_{variation_id}.png"
            output_path = os.path.join(config.GENERATED_IMAGES_DIR, output_filename)

            print(f"Generating {variation['description']}...")

            try:
                result = self.generate_image(
                    prompt=variation['prompt'],
                    reference_image=reference_image,
                    aspect_ratio=aspect_ratio,
                    output_path=output_path
                )

                result['variation'] = variation
                result['variation_id'] = variation_id
                results.append(result)

                print(f"✓ Saved to {output_path}")

            except Exception as e:
                print(f"✗ Error generating variation {variation_id}: {str(e)}")
                results.append({
                    'error': str(e),
                    'variation': variation,
                    'variation_id': variation_id
                })

        return results

    def generate_with_editing(
        self,
        base_image_path: str,
        edit_prompt: str,
        aspect_ratio: str = config.DEFAULT_ASPECT_RATIO,
        output_path: Optional[str] = None
    ) -> dict:
        """
        Edit an existing image using text prompts.

        Args:
            base_image_path: Path to the image to edit
            edit_prompt: Instructions for editing
            aspect_ratio: Aspect ratio for output
            output_path: Path to save edited image

        Returns:
            dict with generated image and metadata
        """
        # Build editing prompt
        full_prompt = f"""Using the provided image, {edit_prompt}

Keep everything else in the image exactly the same, preserving the original
style, lighting, and composition. Maintain professional advertising quality."""

        return self.generate_image(
            prompt=full_prompt,
            reference_image=base_image_path,
            aspect_ratio=aspect_ratio,
            output_path=output_path
        )


if __name__ == "__main__":
    # Example usage
    generator = AdImageGenerator()

    # Test text-to-image
    result = generator.generate_image(
        prompt="A professional advertising photo of a happy person wearing a red jacket, "
               "bright studio lighting, minimalist background, photorealistic",
        output_path="test_generation.png"
    )

    if result['image']:
        print(f"Image generated successfully!")
        print(f"Size: {result['image'].size}")
