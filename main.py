"""
Main workflow for analyzing Meta ads and generating variations.

This script:
1. Analyzes a winning ad to understand why it works
2. Generates variation prompts based on the analysis
3. Creates new image variations using Gemini
"""
import os
import sys
import argparse
import json
from datetime import datetime
from image_analyzer import AdAnalyzer
from variation_generator import VariationGenerator
from image_generator import AdImageGenerator
import config


class AdVariationPipeline:
    """Main pipeline for analyzing ads and generating variations."""

    def __init__(self):
        """Initialize the pipeline with all necessary components."""
        self.analyzer = AdAnalyzer()
        self.variation_generator = VariationGenerator()
        self.image_generator = AdImageGenerator()

    def run(
        self,
        input_image_path: str,
        ad_context: str = "",
        num_variations: int = 5,
        aspect_ratio: str = "1:1",
        variation_types: list = None,
        use_reference_image: bool = True
    ) -> dict:
        """
        Run the complete pipeline.

        Args:
            input_image_path: Path to the winning ad image
            ad_context: Optional context about the ad performance
            num_variations: Number of variations to generate (default: 5)
            aspect_ratio: Aspect ratio for generated images
            variation_types: Types of variations to apply
            use_reference_image: Whether to use the input image as reference

        Returns:
            dict containing all results and metadata
        """
        print("=" * 70)
        print("META AD VARIATION PIPELINE")
        print("=" * 70)
        print(f"\nInput Image: {input_image_path}")
        print(f"Variations to Generate: {num_variations}")
        print(f"Aspect Ratio: {aspect_ratio}")
        print()

        # Step 1: Analyze the ad
        print("STEP 1: Analyzing winning ad...")
        print("-" * 70)
        analysis = self.analyzer.analyze_ad(input_image_path, ad_context)
        print(analysis['raw_analysis'])
        print()

        # Step 2: Generate variation prompts
        print("STEP 2: Generating variation prompts...")
        print("-" * 70)
        variations = self.variation_generator.generate_variations(
            base_analysis=analysis,
            num_variations=num_variations,
            variation_types=variation_types
        )

        for i, var in enumerate(variations, 1):
            print(f"{i}. {var['description']}")
        print()

        # Step 3: Generate images
        print("STEP 3: Generating images with Gemini...")
        print("-" * 70)

        # Create a timestamped output directory for this run
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = os.path.join(config.OUTPUT_DIR, f"run_{timestamp}")
        os.makedirs(run_dir, exist_ok=True)

        # Use reference image if requested
        reference_image = input_image_path if use_reference_image else None

        results = self.image_generator.generate_variations(
            variations=variations,
            reference_image=reference_image,
            aspect_ratio=aspect_ratio,
            output_prefix=f"run_{timestamp}/variation"
        )

        # Step 4: Save metadata
        print()
        print("STEP 4: Saving metadata...")
        print("-" * 70)

        metadata = {
            'timestamp': timestamp,
            'input_image': input_image_path,
            'ad_context': ad_context,
            'num_variations': num_variations,
            'aspect_ratio': aspect_ratio,
            'variation_types': variation_types,
            'analysis': analysis,
            'variations': [
                {
                    'variation_id': r.get('variation_id'),
                    'description': r['variation']['description'],
                    'elements': r['variation']['elements'],
                    'output_path': r.get('path'),
                    'error': r.get('error')
                }
                for r in results
            ]
        }

        metadata_path = os.path.join(run_dir, 'metadata.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)

        print(f"Metadata saved to: {metadata_path}")
        print()

        # Summary
        print("=" * 70)
        print("PIPELINE COMPLETE!")
        print("=" * 70)
        successful = sum(1 for r in results if 'error' not in r)
        print(f"Successfully generated: {successful}/{num_variations} variations")
        print(f"Output directory: {run_dir}")
        print()

        return {
            'analysis': analysis,
            'variations': variations,
            'results': results,
            'metadata': metadata,
            'output_dir': run_dir
        }


def main():
    """Command-line interface for the ad variation pipeline."""
    parser = argparse.ArgumentParser(
        description="Generate variations of winning Meta ads using Gemini"
    )
    parser.add_argument(
        'input_image',
        help='Path to the winning ad image'
    )
    parser.add_argument(
        '--context',
        default='',
        help='Context about the ad (e.g., "CTR: 2.3%%, CPC: $0.45")'
    )
    parser.add_argument(
        '--num-variations',
        type=int,
        default=5,
        help='Number of variations to generate (default: 5)'
    )
    parser.add_argument(
        '--aspect-ratio',
        default='1:1',
        choices=['1:1', '16:9', '9:16', '4:3', '3:4', '2:3', '3:2'],
        help='Aspect ratio for generated images (default: 1:1)'
    )
    parser.add_argument(
        '--no-reference',
        action='store_true',
        help='Generate from scratch without using input image as reference'
    )
    parser.add_argument(
        '--variation-types',
        nargs='+',
        default=['clothing', 'lighting', 'background', 'mood'],
        choices=['clothing', 'lighting', 'background', 'mood'],
        help='Types of variations to apply'
    )

    args = parser.parse_args()

    # Validate input image exists
    if not os.path.exists(args.input_image):
        print(f"Error: Image file not found: {args.input_image}")
        sys.exit(1)

    # Run the pipeline
    try:
        pipeline = AdVariationPipeline()
        pipeline.run(
            input_image_path=args.input_image,
            ad_context=args.context,
            num_variations=args.num_variations,
            aspect_ratio=args.aspect_ratio,
            variation_types=args.variation_types,
            use_reference_image=not args.no_reference
        )
    except Exception as e:
        print(f"\nError: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
