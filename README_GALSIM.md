# GalSim Synthetic Training Data Generator for StarNet

This toolkit generates high-fidelity synthetic astronomical training data using GalSim. It creates paired images - one with stars and one without (starless) - perfect for training StarNet or similar star removal neural networks.

## Features

✨ **Realistic Astronomical Backgrounds**
- Emission nebulae (H-alpha regions)
- Reflection nebulae (wispy, filamentary structures)
- Dark nebulae (absorption features)
- Gradients and flat backgrounds
- Fractal-like turbulent structures

🌟 **Realistic Star Fields**
- Customizable star counts and densities
- Multiple PSF types (Gaussian, Moffat, Kolmogorov, Airy)
- Realistic magnitude distribution (more faint stars than bright)
- Variable seeing conditions

🌌 **Galaxy Support**
- Spiral galaxies (disk + bulge)
- Elliptical galaxies
- Irregular galaxies
- Realistic size and flux distributions

📊 **Quality Features**
- Realistic Poisson + Gaussian noise
- Configurable sky background levels
- Read noise simulation
- Metadata tracking for all parameters

## Installation

```bash
pip install galsim numpy astropy pillow matplotlib --break-system-packages
```

## Quick Start

### Generate Sample Images

```bash
python galsim_generator.py
```

This creates 3 demo image pairs in `synthetic_training_data/`:
- Emission nebula with dense stars
- Reflection nebula with sparse stars  
- Galaxy field with medium stars

### Generate a Training Batch

Generate 100 diverse training pairs:

```bash
python batch_generator.py --n_images 100 --output_dir train
```

With crops (multiplies dataset 4x):

```bash
python batch_generator.py --n_images 50 --generate_crops --n_crops 4
```

### Visualize Results

View dataset statistics:
```bash
python visualize_training_data.py --mode stats
```

View a grid of samples:
```bash
python visualize_training_data.py --mode grid --n_samples 9
```

View a specific image pair:
```bash
python visualize_training_data.py --mode single --file synth_0000.tif
```

## Configuration Options

### Background Types

**emission** - Bright H-alpha emission nebulae
- Multi-scale turbulent structure
- Bright HII region knots
- Best for: Training on typical narrowband targets

**reflection** - Reflection nebulae
- Wispy, filamentary structures
- Lower surface brightness
- Best for: Dust reflection regions

**dark** - Dark nebulae
- Absorption features
- Bright background with dark patches
- Best for: Molecular cloud regions

**gradient** - Simple gradients
- Radial or linear gradients
- Best for: Testing robustness

**flat** - Flat backgrounds
- Minimal structure
- Best for: Galaxy fields or basic testing

### Star Density Levels

**sparse** - ~250-350 stars per image
- Good for: Wide-field, high galactic latitude

**medium** - ~400-600 stars per image  
- Good for: Typical Milky Way fields

**dense** - ~700-1000 stars per image
- Good for: Milky Way core, rich fields

### PSF Types

**moffat** (recommended)
- Most realistic for ground-based imaging
- Beta parameter = 3.5 (typical atmospheric seeing)

**gaussian**
- Simple Gaussian profile
- Good for testing

**kolmogorov**
- Atmospheric turbulence PSF
- Most physically accurate for telescopes

**airy**
- Diffraction-limited
- Good for space telescopes or excellent seeing

## Usage Examples

### Generate Specific Configuration

```python
from galsim_generator import AstroImageGenerator

# Create generator
gen = AstroImageGenerator(image_size=1024, pixel_scale=1.0, random_seed=42)

# Configuration
config = {
    'background_type': 'emission',
    'complexity': 0.7,
    'add_galaxies': False,
    'n_stars': 600,
    'star_density': 'dense',
    'psf_type': 'moffat',
    'seeing_fwhm': 3.0,
    'add_noise': True,
    'noise_type': 'combined',
    'sky_level': 100,
    'read_noise': 5
}

# Generate
img_stars, img_starless, metadata = gen.generate_training_pair(config)

# Save
gen.save_as_tif(img_stars, 'my_image_stars.tif')
gen.save_as_tif(img_starless, 'my_image_starless.tif')
```

### Generate Batch with Custom Parameters

```python
from batch_generator import BatchGenerator

batch = BatchGenerator(output_dir='train', seed_start=12345)
batch.generate_batch(n_images=200, image_size=1024, pixel_scale=1.0)

# Add crops for data augmentation
batch.generate_crops(n_crops_per_image=4, crop_size=512)
```

### Customize for Your Telescope

Match your telescope's characteristics:

```python
config = {
    'psf_type': 'moffat',
    'seeing_fwhm': 2.5,  # Your typical FWHM in pixels
    'pixel_scale': 1.65,  # Your pixel scale in arcsec/pixel
    'sky_level': 120,     # Typical sky background in your images
    'read_noise': 4.5,    # Your camera's read noise
}
```

## Output Structure

```
train/
├── synthetic/
│   ├── original/          # Images WITH stars
│   │   ├── synth_0000.tif
│   │   ├── synth_0001.tif
│   │   └── ...
│   └── starless/          # Images WITHOUT stars (ground truth)
│       ├── synth_0000.tif
│       ├── synth_0001.tif
│       └── ...
└── metadata/              # JSON metadata for each image
    ├── synth_0000.json
    ├── synth_0001.json
    └── ...
```

This structure matches what StarNet expects for training!

## Advanced Usage

### Create Multi-Scale Training Set

Generate images at different scales:

```bash
# Large images
python batch_generator.py --n_images 50 --image_size 2048

# Medium images  
python batch_generator.py --n_images 100 --image_size 1024

# Small images
python batch_generator.py --n_images 150 --image_size 512
```

### Simulate Different Instruments

**Refractor (typical FSQ-like)**:
```python
config = {
    'psf_type': 'gaussian',
    'seeing_fwhm': 2.5,
    'pixel_scale': 1.0,
}
```

**Reflector with good seeing**:
```python
config = {
    'psf_type': 'moffat',
    'seeing_fwhm': 3.0,
    'pixel_scale': 1.2,
}
```

**Reflector with mediocre seeing**:
```python
config = {
    'psf_type': 'moffat',
    'seeing_fwhm': 4.5,
    'pixel_scale': 1.5,
}
```

**Space telescope**:
```python
config = {
    'psf_type': 'airy',
    'pixel_scale': 0.05,
}
```

## Training Recommendations

### Dataset Composition

For best StarNet training results:

**200-300 images total**:
- 40% emission nebulae (dense/medium stars)
- 25% reflection nebulae (sparse/medium stars)
- 15% dark nebulae
- 10% flat backgrounds (medium/dense stars)
- 10% gradient backgrounds

**Diversity is key**:
- Vary star densities
- Vary seeing conditions (2.0-5.0 pixel FWHM)
- Vary background complexity
- Include some galaxies (but not too many)

### Quality Checks

Before training, verify:
1. Starless images have NO stars visible
2. Background structure is preserved perfectly
3. No artifacts or unrealistic patterns
4. Brightness range similar to real data
5. Star sizes match your actual telescope

Use the visualization tools:
```bash
python visualize_training_data.py --mode stats
```

## Metadata Format

Each JSON file contains:
```json
{
  "config": {
    "background_type": "emission",
    "complexity": 0.65,
    "n_stars": 587,
    "psf_type": "moffat",
    "seeing_fwhm": 3.2
  },
  "star_metadata": {
    "n_stars": 587,
    "positions": [[x1, y1], [x2, y2], ...],
    "magnitudes": [mag1, mag2, ...],
    "psf_type": "moffat",
    "seeing_fwhm": 3.2
  },
  "generation_time": "2026-02-11T20:33:15.123456",
  "image_size": 1024,
  "pixel_scale": 1.0
}
```

## Combining with Real Data

For best results, combine synthetic data with real telescope data:

1. **Phase 1**: Train on 200 synthetic images
2. **Phase 2**: Fine-tune with 50 real archive images
3. **Phase 3**: Final tuning with 50 images from YOUR telescope

This gives you a robust model that:
- Learns the basic task (synthetic)
- Handles real astronomical features (archive)
- Optimizes for your specific equipment (your data)

## Troubleshooting

**Images too bright/dark**:
Adjust `sky_level` in config (50-200 typical range)

**Stars too small/large**:
Adjust `seeing_fwhm` (2.0-5.0 pixels typical)

**Not enough/too many stars**:
Adjust `n_stars` directly or use `star_density` preset

**Memory warnings**:
Normal for large galaxies - safe to ignore unless crash occurs

**Background too simple/complex**:
Adjust `complexity` parameter (0.0-1.0)

## Command Line Reference

### batch_generator.py
```bash
--n_images N          # Number of image pairs to generate
--image_size SIZE     # Image size in pixels (default: 1024)
--pixel_scale SCALE   # Pixel scale arcsec/pixel (default: 1.0)
--output_dir DIR      # Output directory (default: 'train')
--seed SEED          # Random seed (default: 42)
--generate_crops      # Also generate cropped versions
--n_crops N          # Crops per image (default: 4)
--crop_size SIZE     # Crop size in pixels (default: 512)
```

### visualize_training_data.py
```bash
--train_dir DIR      # Training data directory (default: 'train')
--mode MODE          # Mode: 'single', 'grid', 'stats'
--file FILE          # File to visualize (single mode)
--n_samples N        # Number of samples (grid mode, default: 9)
```

## Performance Notes

**Generation speed**: ~1-3 seconds per image pair (1024×1024)
**Memory usage**: ~500MB - 2GB per image (depends on galaxy complexity)
**Disk space**: ~2-3 MB per image pair (8-bit TIFF)

For 200 training pairs: 
- Time: 5-10 minutes
- Disk: ~600 MB

## Next Steps

Once you have synthetic training data:

1. **Organize for StarNet**: Data is already in correct structure!
   
2. **Combine with Archive Data**: Add real astronomical images
   
3. **Add Your Telescope Data**: Use exposure bracketing method
   
4. **Train StarNet**:
   ```bash
   python starnet.py train
   ```

5. **Evaluate**: Test on held-out validation set

6. **Iterate**: Adjust synthetic parameters based on results

## Citation

If you use this tool, please cite:
- GalSim: Rowe et al. (2015)
- StarNet: Original nekitmm implementation

## License

MIT License - Free to use and modify

---

**Happy Training! 🌟🔭**

For questions or issues, consult the GalSim documentation:
https://galsim-developers.github.io/GalSim/
