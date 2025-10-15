"""
Example usage of the Ad Variation Pipeline.

This script demonstrates different ways to use the pipeline programmatically.
"""
from main import AdVariationPipeline
from variation_generator import VariationGenerator
from image_analyzer import AdAnalyzer


def example_1_basic_pipeline():
    """Example 1: Basic pipeline usage with all defaults."""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Basic Pipeline Usage")
    print("=" * 70)

    pipeline = AdVariationPipeline()

    results = pipeline.run(
        input_image_path="path/to/your/ad.jpg",  # Replace with your image
        ad_context="Facebook ad, 2.3% CTR, $0.45 CPC",
        num_variations=5
    )

    print(f"\nGenerated {len(results['results'])} variations")
    print(f"Output directory: {results['output_dir']}")


def example_2_custom_variations():
    """Example 2: Custom variation types and settings."""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Custom Variation Types")
    print("=" * 70)

    pipeline = AdVariationPipeline()

    results = pipeline.run(
        input_image_path="path/to/your/ad.jpg",  # Replace with your image
        num_variations=3,
        aspect_ratio="16:9",  # Instagram feed format
        variation_types=['clothing', 'lighting'],  # Only vary these
        use_reference_image=True
    )


def example_3_just_analysis():
    """Example 3: Just analyze an ad without generating variations."""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Analysis Only")
    print("=" * 70)

    analyzer = AdAnalyzer()

    analysis = analyzer.analyze_ad(
        image_path="path/to/your/ad.jpg",  # Replace with your image
        ad_context="High-performing ad, 3.1% CTR, 50k impressions"
    )

    print("\nAnalysis Results:")
    print("-" * 70)
    print(analysis['raw_analysis'])

    print("\nParsed Insights:")
    print("-" * 70)
    insights = analysis['parsed_insights']
    print(f"Target Audience: {insights['target_audience']}")
    print(f"Color Scheme: {insights['color_scheme']}")


def example_4_custom_variation_elements():
    """Example 4: Create variations with specific custom elements."""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Custom Variation Elements")
    print("=" * 70)

    generator = VariationGenerator()

    # Create a custom variation with specific requirements
    custom_variation = generator.generate_custom_variation(
        base_analysis="Professional ad with person in business attire",
        custom_elements={
            'clothing_color': 'navy blue',
            'lighting': 'soft natural light',
            'background': 'modern office setting',
            'mood': 'professional and confident'
        }
    )

    print("\nCustom Variation Prompt:")
    print("-" * 70)
    print(custom_variation['prompt'])


def example_5_batch_processing():
    """Example 5: Process multiple ads in a batch."""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Batch Processing")
    print("=" * 70)

    pipeline = AdVariationPipeline()

    ads_to_process = [
        {
            'path': 'ad1.jpg',
            'context': 'CTR: 2.1%, CPC: $0.52',
            'num_variations': 3
        },
        {
            'path': 'ad2.jpg',
            'context': 'CTR: 3.4%, CPC: $0.38',
            'num_variations': 5
        },
        {
            'path': 'ad3.jpg',
            'context': 'CTR: 1.9%, CPC: $0.61',
            'num_variations': 4
        }
    ]

    batch_results = []

    for ad in ads_to_process:
        print(f"\nProcessing {ad['path']}...")

        try:
            results = pipeline.run(
                input_image_path=ad['path'],
                ad_context=ad['context'],
                num_variations=ad['num_variations']
            )
            batch_results.append({
                'ad': ad['path'],
                'status': 'success',
                'results': results
            })
        except Exception as e:
            print(f"Error processing {ad['path']}: {str(e)}")
            batch_results.append({
                'ad': ad['path'],
                'status': 'error',
                'error': str(e)
            })

    # Summary
    successful = sum(1 for r in batch_results if r['status'] == 'success')
    print(f"\nBatch Processing Complete:")
    print(f"Successful: {successful}/{len(ads_to_process)}")


def example_6_different_aspect_ratios():
    """Example 6: Generate variations for different social media platforms."""
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Multi-Platform Variations")
    print("=" * 70)

    pipeline = AdVariationPipeline()

    platforms = {
        'Facebook Feed': '1:1',
        'Instagram Story': '9:16',
        'Instagram Post': '4:5',
        'Twitter': '16:9',
        'LinkedIn': '1:1'
    }

    for platform, ratio in platforms.items():
        print(f"\nGenerating for {platform} ({ratio})...")

        results = pipeline.run(
            input_image_path="path/to/your/ad.jpg",  # Replace with your image
            num_variations=2,
            aspect_ratio=ratio
        )


if __name__ == "__main__":
    print("""
    📚 Ad Variation Pipeline - Example Usage

    This file contains several examples of how to use the pipeline.
    Uncomment the example you want to run and update the image paths.
    """)

    # Uncomment the example you want to run:

    # example_1_basic_pipeline()
    # example_2_custom_variations()
    # example_3_just_analysis()
    # example_4_custom_variation_elements()
    # example_5_batch_processing()
    # example_6_different_aspect_ratios()

    print("\n💡 Tip: Edit this file and uncomment an example to run it!")
