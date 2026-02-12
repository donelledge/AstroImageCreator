#!/usr/bin/env python3
"""
GalSim Synthetic Training Data Generator for StarNet

This script generates high-fidelity astronomical images with realistic:
- Background nebulosity (emission, reflection, dark nebulae)
- Galaxies
- Star fields with realistic PSF
- Noise characteristics

Outputs paired images: one with stars, one without (starless)
"""

import galsim
import numpy as np
from astropy.io import fits
from PIL import Image
import os
import json
from datetime import datetime

class AstroImageGenerator:
    """Generate realistic astronomical images for StarNet training"""
    
    def __init__(self, image_size=1024, pixel_scale=1.0, random_seed=None):
        """
        Initialize the image generator
        
        Parameters:
        -----------
        image_size : int
            Size of output image in pixels (square)
        pixel_scale : float
            Pixel scale in arcsec/pixel (1.0 = typical amateur setup)
        random_seed : int or None
            Random seed for reproducibility
        """
        self.image_size = image_size
        self.pixel_scale = pixel_scale
        self.rng = galsim.UniformDeviate(random_seed) if random_seed else galsim.UniformDeviate()
        
    def create_background_nebulosity(self, background_type='emission', complexity=0.5):
        """
        Create realistic background nebulosity
        
        Parameters:
        -----------
        background_type : str
            'emission' - H-alpha emission nebula (bright, structured)
            'reflection' - Reflection nebula (wispy, blue-ish)
            'dark' - Dark nebula (obscuring, gradients)
            'gradient' - Simple gradient background
            'flat' - Flat background
        complexity : float (0-1)
            How complex/structured the nebulosity should be
        """
        image = galsim.ImageF(self.image_size, self.image_size, scale=self.pixel_scale)
        
        if background_type == 'flat':
            # Simple flat background with slight noise
            image.array[:] = 100  # Base level
            
        elif background_type == 'gradient':
            # Linear or radial gradient
            y, x = np.ogrid[:self.image_size, :self.image_size]
            center_x, center_y = self.image_size // 2, self.image_size // 2
            
            # Radial gradient
            r = np.sqrt((x - center_x)**2 + (y - center_y)**2)
            gradient = 200 * (1 - r / np.max(r))
            image.array[:] = gradient + 50
            
        elif background_type == 'emission':
            # Emission nebula - fractal-like structure
            image.array[:] = 50  # Base level
            
            # Add multiple scales of turbulence
            scales = [self.image_size // 8, self.image_size // 4, self.image_size // 2]
            for scale in scales:
                turbulence = self._generate_turbulent_field(scale, complexity)
                image.array[:] += turbulence * 150
                
            # Add bright knots (HII regions)
            n_knots = int(5 * complexity)
            for _ in range(n_knots):
                x = self.rng() * self.image_size
                y = self.rng() * self.image_size
                sigma = 20 + self.rng() * 40
                amplitude = 300 + self.rng() * 200
                
                gauss = galsim.Gaussian(sigma=sigma * self.pixel_scale)
                stamp = gauss.drawImage(scale=self.pixel_scale, nx=self.image_size, ny=self.image_size)
                stamp.setCenter(x, y)
                image += stamp * amplitude
                
        elif background_type == 'reflection':
            # Reflection nebula - wispy, filamentary
            image.array[:] = 30  # Darker base
            
            # Wispy filaments
            for _ in range(int(10 * complexity)):
                x_start = self.rng() * self.image_size
                y_start = self.rng() * self.image_size
                angle = self.rng() * 360
                length = 100 + self.rng() * 200
                width = 10 + self.rng() * 20
                
                filament = self._create_filament(x_start, y_start, angle, length, width)
                image.array[:] += filament * (50 + self.rng() * 100)
                
        elif background_type == 'dark':
            # Dark nebula - absorption features
            image.array[:] = 200  # Bright background
            
            # Dark patches
            n_patches = int(3 * complexity + 1)
            for _ in range(n_patches):
                x = self.rng() * self.image_size
                y = self.rng() * self.image_size
                sigma = 50 + self.rng() * 100
                
                # Negative Gaussian (absorption)
                gauss = galsim.Gaussian(sigma=sigma * self.pixel_scale)
                stamp = gauss.drawImage(scale=self.pixel_scale, nx=self.image_size, ny=self.image_size)
                stamp.setCenter(x, y)
                image -= stamp * (100 + self.rng() * 50)
                
        # Ensure no negative values
        image.array[image.array < 0] = 0
        
        return image
    
    def _generate_turbulent_field(self, scale, complexity):
        """Generate turbulent/fractal noise field"""
        from scipy.ndimage import gaussian_filter
        
        # Generate random noise
        noise = np.random.randn(self.image_size, self.image_size)
        
        # Smooth at different scales
        smoothed = gaussian_filter(noise, sigma=scale * complexity)
        
        # Normalize
        smoothed = (smoothed - smoothed.min()) / (smoothed.max() - smoothed.min())
        
        return smoothed
    
    def _create_filament(self, x_start, y_start, angle, length, width):
        """Create a filamentary structure"""
        filament = np.zeros((self.image_size, self.image_size))
        
        # Create line path
        angle_rad = np.radians(angle)
        n_points = int(length / 2)
        
        for i in range(n_points):
            t = i / n_points
            x = int(x_start + length * t * np.cos(angle_rad))
            y = int(y_start + length * t * np.sin(angle_rad))
            
            if 0 <= x < self.image_size and 0 <= y < self.image_size:
                # Add Gaussian blob at each point
                y_grid, x_grid = np.ogrid[:self.image_size, :self.image_size]
                dist = np.sqrt((x_grid - x)**2 + (y_grid - y)**2)
                filament += np.exp(-dist**2 / (2 * width**2))
                
        return filament
    
    def add_galaxies(self, image, n_galaxies=5, galaxy_types=None):
        """
        Add realistic galaxies to the image
        
        Parameters:
        -----------
        image : galsim.Image
            Image to add galaxies to
        n_galaxies : int
            Number of galaxies to add
        galaxy_types : list or None
            List of galaxy types: 'spiral', 'elliptical', 'irregular'
        """
        if galaxy_types is None:
            galaxy_types = ['spiral', 'elliptical', 'irregular']
            
        for i in range(n_galaxies):
            # Random position (avoid edges)
            margin = 100
            x = margin + self.rng() * (self.image_size - 2*margin)
            y = margin + self.rng() * (self.image_size - 2*margin)
            
            # Random type
            gal_type = galaxy_types[int(self.rng() * len(galaxy_types))]
            
            if gal_type == 'spiral':
                # Spiral galaxy with disk and bulge
                disk = galsim.Exponential(half_light_radius=20 + self.rng() * 30)
                bulge = galsim.DeVaucouleurs(half_light_radius=5 + self.rng() * 10)
                galaxy = 0.7 * disk + 0.3 * bulge
                
                # Add spiral arms (approximation with shear)
                galaxy = galaxy.shear(g1=0.2, g2=0.1)
                
            elif gal_type == 'elliptical':
                # Elliptical galaxy
                galaxy = galsim.DeVaucouleurs(half_light_radius=10 + self.rng() * 25)
                galaxy = galaxy.shear(g1=0.3 + self.rng() * 0.3, g2=0.1)
                
            else:  # irregular
                # Irregular galaxy (simplified as distorted exponential)
                galaxy = galsim.Exponential(half_light_radius=15 + self.rng() * 20)
                galaxy = galaxy.shear(g1=self.rng() * 0.5, g2=self.rng() * 0.5)
            
            # Random rotation
            galaxy = galaxy.rotate(self.rng() * 360 * galsim.degrees)
            
            # Random flux (magnitude)
            flux = 100 + self.rng() * 500
            galaxy = galaxy.withFlux(flux)
            
            # Draw galaxy at position
            try:
                stamp = galaxy.drawImage(scale=self.pixel_scale)
                stamp.setCenter(x, y)
                
                # Add to image (only within bounds)
                overlap = stamp.bounds & image.bounds
                if overlap.isDefined() and overlap.area() > 0:
                    image[overlap] += stamp[overlap]
            except:
                # Skip this galaxy if there's an issue
                continue
                
        return image
    
    def create_star_field(self, n_stars=500, star_density='medium', 
                         psf_type='gaussian', seeing_fwhm=3.0):
        """
        Create a realistic star field
        
        Parameters:
        -----------
        n_stars : int
            Number of stars to generate
        star_density : str
            'sparse', 'medium', 'dense' - adjusts n_stars automatically
        psf_type : str
            'gaussian' - Simple Gaussian PSF
            'moffat' - Moffat PSF (more realistic)
            'kolmogorov' - Kolmogorov PSF (atmospheric turbulence)
            'airy' - Airy disk (diffraction limited)
        seeing_fwhm : float
            FWHM of PSF in pixels
        """
        # Adjust star count based on density
        density_multipliers = {'sparse': 0.5, 'medium': 1.0, 'dense': 2.0}
        n_stars = int(n_stars * density_multipliers.get(star_density, 1.0))
        
        # Create star image (stars only)
        star_image = galsim.ImageF(self.image_size, self.image_size, scale=self.pixel_scale)
        
        # Create PSF
        if psf_type == 'gaussian':
            psf = galsim.Gaussian(fwhm=seeing_fwhm * self.pixel_scale)
        elif psf_type == 'moffat':
            psf = galsim.Moffat(fwhm=seeing_fwhm * self.pixel_scale, beta=3.5)
        elif psf_type == 'kolmogorov':
            psf = galsim.Kolmogorov(fwhm=seeing_fwhm * self.pixel_scale)
        elif psf_type == 'airy':
            psf = galsim.Airy(lam=700, diam=0.1)  # 700nm, 10cm aperture
        else:
            psf = galsim.Gaussian(fwhm=seeing_fwhm * self.pixel_scale)
        
        # Generate stars with realistic magnitude distribution
        star_positions = []
        star_magnitudes = []
        
        for i in range(n_stars):
            # Random position
            x = self.rng() * self.image_size
            y = self.rng() * self.image_size
            
            # Magnitude distribution (more faint stars than bright)
            # Using power law distribution
            mag = 8 + np.abs(self.rng() * 8)  # Mag 8-16
            
            # Convert magnitude to flux
            # Brighter magnitude = higher flux
            flux = 10000 * 10**(-0.4 * (mag - 8))
            
            # Add small flux variation
            flux *= (0.8 + self.rng() * 0.4)
            
            star_positions.append((x, y))
            star_magnitudes.append(mag)
            
            # Create star
            star = psf.withFlux(flux)
            
            # Draw star
            stamp = star.drawImage(scale=self.pixel_scale, nx=32, ny=32)
            stamp.setCenter(x, y)
            
            bounds = stamp.bounds & star_image.bounds
            if bounds.isDefined() and bounds.area() > 0:
                star_image[bounds] += stamp[bounds]
        
        # Store star metadata
        metadata = {
            'n_stars': n_stars,
            'positions': star_positions,
            'magnitudes': star_magnitudes,
            'psf_type': psf_type,
            'seeing_fwhm': seeing_fwhm
        }
        
        return star_image, metadata
    
    def add_noise(self, image, noise_type='gaussian', sky_level=100, read_noise=5):
        """
        Add realistic noise to image
        
        Parameters:
        -----------
        image : galsim.Image
            Image to add noise to
        noise_type : str
            'gaussian' - Simple Gaussian noise
            'poisson' - Poisson (photon) noise
            'combined' - Poisson + Gaussian (realistic)
        sky_level : float
            Sky background level (ADU)
        read_noise : float
            Read noise (electrons)
        """
        if noise_type == 'gaussian':
            noise = galsim.GaussianNoise(rng=self.rng, sigma=read_noise)
            image.addNoise(noise)
            
        elif noise_type == 'poisson':
            # Poisson noise from sky background
            noise = galsim.PoissonNoise(rng=self.rng, sky_level=sky_level)
            image.addNoise(noise)
            
        elif noise_type == 'combined':
            # Realistic: Poisson from signal + Gaussian read noise
            # First add Poisson
            poisson = galsim.PoissonNoise(rng=self.rng, sky_level=sky_level)
            image.addNoise(poisson)
            
            # Then add Gaussian read noise
            gaussian = galsim.GaussianNoise(rng=self.rng, sigma=read_noise)
            image.addNoise(gaussian)
            
        return image
    
    def generate_training_pair(self, config):
        """
        Generate a complete training pair: image with stars and starless image
        
        Parameters:
        -----------
        config : dict
            Configuration dictionary with all parameters
            
        Returns:
        --------
        image_with_stars : galsim.Image
            Full image including stars
        image_starless : galsim.Image
            Same image without stars
        metadata : dict
            Information about the generated images
        """
        # Create background
        background = self.create_background_nebulosity(
            background_type=config.get('background_type', 'emission'),
            complexity=config.get('complexity', 0.5)
        )
        
        # Add galaxies if requested
        if config.get('add_galaxies', False):
            background = self.add_galaxies(
                background,
                n_galaxies=config.get('n_galaxies', 5),
                galaxy_types=config.get('galaxy_types', None)
            )
        
        # Create starless version (background + galaxies only)
        image_starless = background.copy()
        
        # Add noise to starless
        if config.get('add_noise', True):
            self.add_noise(
                image_starless,
                noise_type=config.get('noise_type', 'combined'),
                sky_level=config.get('sky_level', 100),
                read_noise=config.get('read_noise', 5)
            )
        
        # Create star field
        star_field, star_metadata = self.create_star_field(
            n_stars=config.get('n_stars', 500),
            star_density=config.get('star_density', 'medium'),
            psf_type=config.get('psf_type', 'moffat'),
            seeing_fwhm=config.get('seeing_fwhm', 3.0)
        )
        
        # Combine: background + stars
        image_with_stars = background.copy()
        image_with_stars += star_field
        
        # Add noise to combined image
        if config.get('add_noise', True):
            self.add_noise(
                image_with_stars,
                noise_type=config.get('noise_type', 'combined'),
                sky_level=config.get('sky_level', 100),
                read_noise=config.get('read_noise', 5)
            )
        
        # Compile metadata
        metadata = {
            'config': config,
            'star_metadata': star_metadata,
            'generation_time': datetime.now().isoformat(),
            'image_size': self.image_size,
            'pixel_scale': self.pixel_scale
        }
        
        return image_with_stars, image_starless, metadata
    
    def save_as_tif(self, image, filename, bit_depth=8):
        """
        Save GalSim image as TIF file
        
        Parameters:
        -----------
        image : galsim.Image
            Image to save
        filename : str
            Output filename
        bit_depth : int
            8 or 16 bit output
        """
        # Get array
        array = image.array.copy()
        
        # Clip negative values
        array[array < 0] = 0
        
        # Scale to bit depth
        if bit_depth == 8:
            # Scale to 0-255
            array = array - array.min()
            if array.max() > 0:
                array = array / array.max() * 255
            array = array.astype(np.uint8)
        else:  # 16-bit
            # Scale to 0-65535
            array = array - array.min()
            if array.max() > 0:
                array = array / array.max() * 65535
            array = array.astype(np.uint16)
        
        # Save as TIF
        img = Image.fromarray(array)
        img.save(filename)
        
    def save_as_fits(self, image, filename):
        """Save GalSim image as FITS file"""
        fits.writeto(filename, image.array, overwrite=True)


def main():
    """Example usage"""
    
    # Create generator
    generator = AstroImageGenerator(
        image_size=1024,
        pixel_scale=1.0,
        random_seed=12345
    )
    
    # Configuration for different types of images
    configs = [
        {
            'name': 'emission_nebula_dense',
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
        },
        {
            'name': 'reflection_nebula_sparse',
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
        },
        {
            'name': 'galaxy_field',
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
    ]
    
    # Create output directory
    os.makedirs('synthetic_training_data', exist_ok=True)
    
    # Generate images
    for i, config in enumerate(configs):
        print(f"Generating {config['name']}...")
        
        # Generate pair
        img_stars, img_starless, metadata = generator.generate_training_pair(config)
        
        # Save images
        base_name = f"synthetic_{i:03d}_{config['name']}"
        
        generator.save_as_tif(
            img_stars,
            f"synthetic_training_data/{base_name}_with_stars.tif",
            bit_depth=8
        )
        
        generator.save_as_tif(
            img_starless,
            f"synthetic_training_data/{base_name}_starless.tif",
            bit_depth=8
        )
        
        # Save metadata
        with open(f"synthetic_training_data/{base_name}_metadata.json", 'w') as f:
            # Convert non-serializable items
            meta_save = metadata.copy()
            meta_save['star_metadata']['positions'] = [
                [float(x), float(y)] for x, y in metadata['star_metadata']['positions']
            ]
            json.dump(meta_save, f, indent=2)
        
        print(f"  Saved: {base_name}")
    
    print("Done!")


if __name__ == "__main__":
    main()
