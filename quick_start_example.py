#!/usr/bin/env python3
"""
Quick Start Example for AstroImageCreator

This script demonstrates the basic workflow for generating
synthetic astronomical training data.
"""

from galsim_generator import AstroImageGenerator
import os

def main():
    print("=" * 60)
    print("AstroImageCreator - Quick Start Example")
    print("=" * 60)
    print()
    
    # Create output directory
    output_dir = "quick_start_output"
    os.makedirs(output_dir, exist_ok=True)
    print(f"Output directory: {output_dir}/")
    print()
    
    # Example 1: Dense emission nebula
    print("1. Generating dense emission nebula...")
    gen1 = AstroImageGenerator(image_size=1024, pixel_scale=1.0, random_seed=42)
    
    config1 = {
        'background_type': 'emission',
        'complexity': 0.7,
        'add_galaxies': False,
        'n_stars': 800,
        'star_density': 'dense',
        'psf_type': 'moffat',
        'seeing_fwhm': 3.0,
        'add_noise': True,
        'noise_type': 'combined',
        'sky_level': 100,
        'read_noise': 5
    }
    
    img_stars, img_starless, metadata = gen1.generate_training_pair(config1)
    gen1.save_as_tif(img_stars, f"{output_dir}/emission_nebula_stars.tif")
    gen1.save_as_tif(img_starless, f"{output_dir}/emission_nebula_starless.tif")
    print(f"   ✓ Saved: emission_nebula_stars.tif")
    print(f"   ✓ Saved: emission_nebula_starless.tif")
    print()
    
    # Example 2: Sparse reflection nebula
    print("2. Generating sparse reflection nebula...")
    gen2 = AstroImageGenerator(image_size=1024, pixel_scale=1.0, random_seed=123)
    
    config2 = {
        'background_type': 'reflection',
        'complexity': 0.5,
        'add_galaxies': False,
        'n_stars': 300,
        'star_density': 'sparse',
        'psf_type': 'gaussian',
        'seeing_fwhm': 2.5,
        'add_noise': True,
        'noise_type': 'combined',
        'sky_level': 80,
        'read_noise': 4
    }
    
    img_stars, img_starless, metadata = gen2.generate_training_pair(config2)
    gen2.save_as_tif(img_stars, f"{output_dir}/reflection_nebula_stars.tif")
    gen2.save_as_tif(img_starless, f"{output_dir}/reflection_nebula_starless.tif")
    print(f"   ✓ Saved: reflection_nebula_stars.tif")
    print(f"   ✓ Saved: reflection_nebula_starless.tif")
    print()
    
    # Example 3: Galaxy field
    print("3. Generating galaxy field...")
    gen3 = AstroImageGenerator(image_size=1024, pixel_scale=1.0, random_seed=456)
    
    config3 = {
        'background_type': 'flat',
        'complexity': 0.3,
        'add_galaxies': True,
        'n_galaxies': 8,
        'galaxy_types': ['spiral', 'elliptical'],
        'n_stars': 500,
        'star_density': 'medium',
        'psf_type': 'moffat',
        'seeing_fwhm': 3.5,
        'add_noise': True,
        'noise_type': 'combined',
        'sky_level': 100,
        'read_noise': 5
    }
    
    img_stars, img_starless, metadata = gen3.generate_training_pair(config3)
    gen3.save_as_tif(img_stars, f"{output_dir}/galaxy_field_stars.tif")
    gen3.save_as_tif(img_starless, f"{output_dir}/galaxy_field_starless.tif")
    print(f"   ✓ Saved: galaxy_field_stars.tif")
    print(f"   ✓ Saved: galaxy_field_starless.tif")
    print()
    
    # Example 4: Custom configuration for your telescope
    print("4. Generating image with custom telescope settings...")
    gen4 = AstroImageGenerator(image_size=1024, pixel_scale=1.65, random_seed=789)
    
    config4 = {
        'background_type': 'emission',
        'complexity': 0.6,
        'add_galaxies': False,
        'n_stars': 600,
        'star_density': 'medium',
        'psf_type': 'moffat',
        'seeing_fwhm': 2.8,  # Your typical seeing
        'add_noise': True,
        'noise_type': 'combined',
        'sky_level': 120,    # Your sky background
        'read_noise': 4.5    # Your camera read noise
    }
    
    img_stars, img_starless, metadata = gen4.generate_training_pair(config4)
    gen4.save_as_tif(img_stars, f"{output_dir}/custom_telescope_stars.tif")
    gen4.save_as_tif(img_starless, f"{output_dir}/custom_telescope_starless.tif")
    print(f"   ✓ Saved: custom_telescope_stars.tif")
    print(f"   ✓ Saved: custom_telescope_starless.tif")
    print()
    
    print("=" * 60)
    print("Done! Generated 4 example image pairs.")
    print("=" * 60)
    print()
    print("Next steps:")
    print("  1. View the images in:", output_dir + "/")
    print("  2. Generate a full batch: python batch_generator.py --n_images 100")
    print("  3. Visualize statistics: python visualize_training_data.py --mode stats")
    print()
    print("Customize the configurations above to match your telescope!")
    print()


if __name__ == "__main__":
    main()
