#!/usr/bin/env python3
"""
Batch Training Data Generator

Generates large sets of diverse synthetic training data for StarNet
"""

import os
import json
import argparse
from galsim_generator import AstroImageGenerator
import numpy as np


class BatchGenerator:
    """Generate batches of training data with varied parameters"""
    
    def __init__(self, output_dir='train', seed_start=42):
        self.output_dir = output_dir
        self.seed_start = seed_start
        self.image_counter = 0
        
        # Create directory structure matching StarNet expectations
        os.makedirs(f"{output_dir}/synthetic/original", exist_ok=True)
        os.makedirs(f"{output_dir}/synthetic/starless", exist_ok=True)
        os.makedirs(f"{output_dir}/metadata", exist_ok=True)
        
    def generate_varied_configs(self, n_configs):
        """
        Generate n_configs with varied parameters
        
        Returns list of configuration dictionaries
        """
        configs = []
        
        # Background types distribution
        bg_types = ['emission', 'reflection', 'dark', 'gradient', 'flat']
        bg_weights = [0.35, 0.25, 0.15, 0.15, 0.10]  # More emission nebulae
        
        # Star density distribution
        densities = ['sparse', 'medium', 'dense']
        density_weights = [0.2, 0.5, 0.3]
        
        # PSF types
        psf_types = ['moffat', 'gaussian', 'kolmogorov']
        psf_weights = [0.5, 0.3, 0.2]
        
        for i in range(n_configs):
            # Select background type
            bg_type = np.random.choice(bg_types, p=bg_weights)
            
            # Select star density
            density = np.random.choice(densities, p=density_weights)
            
            # Select PSF
            psf_type = np.random.choice(psf_types, p=psf_weights)
            
            # Random parameters
            config = {
                'background_type': bg_type,
                'complexity': 0.3 + np.random.random() * 0.6,  # 0.3-0.9
                'add_galaxies': np.random.random() < 0.3,  # 30% chance
                'n_galaxies': np.random.randint(2, 10) if bg_type in ['flat', 'gradient'] else 0,
                'n_stars': int(500 + np.random.randn() * 200),  # ~300-700 stars
                'star_density': density,
                'psf_type': psf_type,
                'seeing_fwhm': 2.0 + np.random.random() * 2.5,  # 2.0-4.5 pixels
                'add_noise': True,
                'noise_type': 'combined',
                'sky_level': 50 + np.random.random() * 100,  # 50-150
                'read_noise': 3 + np.random.random() * 5,  # 3-8 electrons
            }
            
            configs.append(config)
            
        return configs
    
    def generate_batch(self, n_images, image_size=1024, pixel_scale=1.0):
        """
        Generate a batch of training image pairs
        
        Parameters:
        -----------
        n_images : int
            Number of image pairs to generate
        image_size : int
            Size of images in pixels
        pixel_scale : float
            Pixel scale in arcsec/pixel
        """
        print(f"Generating {n_images} training pairs...")
        print(f"Output directory: {self.output_dir}")
        
        # Generate configurations
        configs = self.generate_varied_configs(n_images)
        
        # Generate images
        for i, config in enumerate(configs):
            # Create generator with unique seed
            seed = self.seed_start + self.image_counter
            generator = AstroImageGenerator(
                image_size=image_size,
                pixel_scale=pixel_scale,
                random_seed=seed
            )
            
            # Generate pair
            img_stars, img_starless, metadata = generator.generate_training_pair(config)
            
            # Create filenames
            filename = f"synth_{self.image_counter:04d}"
            
            # Save with stars (original)
            generator.save_as_tif(
                img_stars,
                f"{self.output_dir}/synthetic/original/{filename}.tif",
                bit_depth=8
            )
            
            # Save starless
            generator.save_as_tif(
                img_starless,
                f"{self.output_dir}/synthetic/starless/{filename}.tif",
                bit_depth=8
            )
            
            # Save metadata
            meta_save = metadata.copy()
            meta_save['star_metadata']['positions'] = [
                [float(x), float(y)] for x, y in metadata['star_metadata']['positions']
            ]
            meta_save['filename'] = filename
            
            with open(f"{self.output_dir}/metadata/{filename}.json", 'w') as f:
                json.dump(meta_save, f, indent=2)
            
            self.image_counter += 1
            
            if (i + 1) % 10 == 0:
                print(f"  Generated {i + 1}/{n_images} pairs...")
        
        print(f"Batch generation complete! Total images: {self.image_counter}")
        
        # Save batch summary
        summary = {
            'total_images': self.image_counter,
            'image_size': image_size,
            'pixel_scale': pixel_scale,
            'output_directory': self.output_dir
        }
        
        with open(f"{self.output_dir}/batch_summary.json", 'w') as f:
            json.dump(summary, f, indent=2)
    
    def generate_crops(self, n_crops_per_image=4, crop_size=512):
        """
        Generate additional training data by cropping existing images
        
        This multiplies your dataset by creating multiple crops from each image
        
        Parameters:
        -----------
        n_crops_per_image : int
            Number of crops to extract from each image
        crop_size : int
            Size of each crop in pixels
        """
        from PIL import Image
        
        print(f"Generating {n_crops_per_image} crops per image...")
        
        # Get list of original images
        original_dir = f"{self.output_dir}/synthetic/original"
        starless_dir = f"{self.output_dir}/synthetic/starless"
        
        original_files = sorted([f for f in os.listdir(original_dir) if f.endswith('.tif')])
        
        crop_counter = 0
        
        for img_file in original_files:
            # Load both versions
            img_orig = Image.open(f"{original_dir}/{img_file}")
            img_starless = Image.open(f"{starless_dir}/{img_file}")
            
            width, height = img_orig.size
            
            # Generate random crops
            for crop_idx in range(n_crops_per_image):
                # Random position (ensure crop fits)
                max_x = width - crop_size
                max_y = height - crop_size
                
                if max_x <= 0 or max_y <= 0:
                    continue
                
                x = np.random.randint(0, max_x)
                y = np.random.randint(0, max_y)
                
                # Crop both versions identically
                box = (x, y, x + crop_size, y + crop_size)
                crop_orig = img_orig.crop(box)
                crop_starless = img_starless.crop(box)
                
                # Save crops
                base_name = img_file.replace('.tif', '')
                crop_name = f"{base_name}_crop{crop_idx:02d}.tif"
                
                crop_orig.save(f"{original_dir}/{crop_name}")
                crop_starless.save(f"{starless_dir}/{crop_name}")
                
                crop_counter += 1
        
        print(f"Generated {crop_counter} additional crops!")


def main():
    parser = argparse.ArgumentParser(description='Generate synthetic training data for StarNet')
    parser.add_argument('--n_images', type=int, default=50,
                       help='Number of image pairs to generate')
    parser.add_argument('--image_size', type=int, default=1024,
                       help='Size of images in pixels')
    parser.add_argument('--pixel_scale', type=float, default=1.0,
                       help='Pixel scale in arcsec/pixel')
    parser.add_argument('--output_dir', type=str, default='train',
                       help='Output directory for training data')
    parser.add_argument('--seed', type=int, default=42,
                       help='Random seed start value')
    parser.add_argument('--generate_crops', action='store_true',
                       help='Generate additional crops from images')
    parser.add_argument('--n_crops', type=int, default=4,
                       help='Number of crops per image')
    parser.add_argument('--crop_size', type=int, default=512,
                       help='Size of crops in pixels')
    
    args = parser.parse_args()
    
    # Create batch generator
    batch_gen = BatchGenerator(
        output_dir=args.output_dir,
        seed_start=args.seed
    )
    
    # Generate main batch
    batch_gen.generate_batch(
        n_images=args.n_images,
        image_size=args.image_size,
        pixel_scale=args.pixel_scale
    )
    
    # Optionally generate crops
    if args.generate_crops:
        batch_gen.generate_crops(
            n_crops_per_image=args.n_crops,
            crop_size=args.crop_size
        )


if __name__ == "__main__":
    main()
