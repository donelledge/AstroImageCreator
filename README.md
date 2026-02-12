# 🌟 AstroImageCreator

**Generate high-fidelity synthetic astronomical images for StarNet training using GalSim**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GalSim](https://img.shields.io/badge/GalSim-2.8+-green.svg)](https://github.com/GalSim-developers/GalSim)

---

## 📖 Overview

AstroImageCreator is a Python toolkit for generating realistic synthetic astronomical images with and without stars. It's specifically designed to create training data for [StarNet](https://github.com/nekitmm/starnet) and similar star removal neural networks.

### Features

✨ **Realistic Astronomical Backgrounds**
- Emission nebulae with fractal turbulence
- Reflection nebulae with filamentary structures
- Dark nebulae with absorption features
- Gradients and flat backgrounds

🌟 **Authentic Star Fields**
- Multiple PSF types (Moffat, Gaussian, Kolmogorov, Airy)
- Realistic magnitude distributions
- Configurable densities (sparse, medium, dense)
- Variable seeing conditions

🌌 **Galaxy Generation**
- Spiral galaxies (disk + bulge)
- Elliptical galaxies
- Irregular galaxies

🔬 **Scientific Accuracy**
- Poisson noise (photon statistics)
- Gaussian read noise (detector)
- Configurable sky backgrounds
- Matches real telescope characteristics

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/donelledge/AstroImageCreator.git
cd AstroImageCreator

# Install dependencies
pip install -r requirements.txt
```

### Generate Sample Images

```bash
# Generate 3 demo image pairs
python galsim_generator.py

# Output: synthetic_training_data/
#   - emission_nebula_dense (with stars + starless)
#   - reflection_nebula_sparse (with stars + starless)
#   - galaxy_field (with stars + starless)
```

### Generate Training Batch

```bash
# Generate 100 diverse training pairs
python batch_generator.py --n_images 100

# With data augmentation (4x multiplier)
python batch_generator.py --n_images 50 --generate_crops --n_crops 4 --crop_size 512
```

### Visualize Results

```bash
# View dataset statistics
python visualize_training_data.py --mode stats

# View grid of samples
python visualize_training_data.py --mode grid --n_samples 9

# Inspect specific image
python visualize_training_data.py --mode single --file synth_0000.tif
```

---

## 📊 Usage Examples

### Basic Usage

```python
from galsim_generator import AstroImageGenerator

# Create generator
gen = AstroImageGenerator(
    image_size=1024,
    pixel_scale=1.0,
    random_seed=42
)

# Configure image parameters
config = {
    'background_type': 'emission',
    'complexity': 0.7,
    'n_stars': 600,
    'star_density': 'dense',
    'psf_type': 'moffat',
    'seeing_fwhm': 3.0,
    'add_noise': True,
    'noise_type': 'combined'
}

# Generate paired images
img_stars, img_starless, metadata = gen.generate_training_pair(config)

# Save outputs
gen.save_as_tif(img_stars, 'output_stars.tif')
gen.save_as_tif(img_starless, 'output_starless.tif')
```

### Batch Generation

```python
from batch_generator import BatchGenerator

# Initialize batch generator
batch = BatchGenerator(output_dir='train', seed_start=42)

# Generate 200 diverse training pairs
batch.generate_batch(n_images=200, image_size=1024)

# Add crops for data augmentation
batch.generate_crops(n_crops_per_image=4, crop_size=512)
```

### Customize for Your Telescope

```python
config = {
    'psf_type': 'moffat',
    'seeing_fwhm': 2.8,      # Your typical FWHM in pixels
    'pixel_scale': 1.65,     # Your pixel scale (arcsec/pixel)
    'sky_level': 120,        # Your sky background level
    'read_noise': 4.5,       # Your camera's read noise
    'background_type': 'emission',
    'star_density': 'medium'
}
```

---

## 📁 Output Structure

The generated training data matches StarNet's expected format:

```
train/
├── synthetic/
│   ├── original/          # Images WITH stars (training input)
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

---

## 🎨 Configuration Options

### Background Types

| Type | Description | Best For |
|------|-------------|----------|
| `emission` | H-alpha emission nebulae | Narrowband targets |
| `reflection` | Wispy reflection nebulae | Dust regions |
| `dark` | Dark nebulae with absorption | Molecular clouds |
| `gradient` | Simple gradients | Testing robustness |
| `flat` | Flat backgrounds | Galaxy fields |

### PSF Types

| Type | Description | Use Case |
|------|-------------|----------|
| `moffat` | Ground-based seeing | **Recommended for most cases** |
| `gaussian` | Simple Gaussian | Quick testing |
| `kolmogorov` | Atmospheric turbulence | Physical accuracy |
| `airy` | Diffraction-limited | Space telescopes |

### Star Densities

| Density | Stars/Image | Typical Use |
|---------|-------------|-------------|
| `sparse` | 250-350 | Wide-field, high galactic latitude |
| `medium` | 400-600 | Typical Milky Way fields |
| `dense` | 700-1000 | Milky Way core, rich fields |

---

## 📚 Documentation

- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project overview and implementation details
- **[GITHUB_UPLOAD_GUIDE.md](GITHUB_UPLOAD_GUIDE.md)** - How to upload and manage this repository
- **README_GALSIM.md** - Detailed GalSim usage guide (if you want technical deep-dive)

---

## 🎯 Use Cases

### For StarNet Training

1. Generate 200-300 synthetic image pairs
2. Combine with real astronomical archive data
3. Add your own telescope data for fine-tuning
4. Train StarNet on the combined dataset

### For Research

- Test star removal algorithms
- Benchmark performance metrics
- Study different PSF effects
- Analyze noise characteristics

### For Education

- Demonstrate astronomical image processing
- Teach image simulation techniques
- Explore PSF convolution effects
- Understand noise in astronomical images

---

## 🛠️ Requirements

- Python 3.8+
- GalSim 2.8+
- NumPy
- Astropy
- Pillow
- Matplotlib
- SciPy

See [requirements.txt](requirements.txt) for complete list.

---

## 📊 Performance

- **Generation speed**: 1-3 seconds per 1024×1024 image pair
- **Memory usage**: 2-4 GB RAM
- **Storage**: ~3 MB per image pair (8-bit TIFF)

**For 200 training pairs**: 
- Time: 5-10 minutes
- Disk: ~600 MB

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **[GalSim](https://github.com/GalSim-developers/GalSim)** - The Great3 challenge collaboration
- **[StarNet](https://github.com/nekitmm/starnet)** - Original star removal neural network by nekitmm
- The astrophotography and astronomical image processing community

---

## 📬 Contact

**Don Elledge**
- GitHub: [@donelledge](https://github.com/donelledge)

---

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

## 🔗 Related Projects

- [StarNet](https://github.com/nekitmm/starnet) - Neural network for star removal
- [GalSim](https://github.com/GalSim-developers/GalSim) - Astronomical image simulation
- [Astropy](https://www.astropy.org/) - Astronomy in Python

---

**Made with ❤️ for the astrophotography community**
