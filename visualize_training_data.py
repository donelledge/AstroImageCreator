#!/usr/bin/env python3
"""
Training Data Visualizer

Visualize generated training pairs to verify quality
"""

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from PIL import Image
import numpy as np
import os
import json


def visualize_training_pair(original_path, starless_path, metadata_path=None):
    """
    Visualize a single training pair
    
    Parameters:
    -----------
    original_path : str
        Path to image with stars
    starless_path : str
        Path to starless image
    metadata_path : str or None
        Path to metadata JSON file
    """
    # Load images
    img_original = np.array(Image.open(original_path))
    img_starless = np.array(Image.open(starless_path))
    
    # Load metadata if available
    metadata = None
    if metadata_path and os.path.exists(metadata_path):
        with open(metadata_path, 'r') as f:
            metadata = json.load(f)
    
    # Create figure
    fig = plt.figure(figsize=(15, 10))
    gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.3, wspace=0.3)
    
    # Original image (with stars)
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.imshow(img_original, cmap='gray', vmin=0, vmax=255)
    ax1.set_title('Original (With Stars)', fontsize=12, fontweight='bold')
    ax1.axis('off')
    
    # Starless image
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.imshow(img_starless, cmap='gray', vmin=0, vmax=255)
    ax2.set_title('Starless (Ground Truth)', fontsize=12, fontweight='bold')
    ax2.axis('off')
    
    # Difference (shows only stars)
    difference = img_original.astype(float) - img_starless.astype(float)
    difference = np.clip(difference, 0, 255)
    
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.imshow(difference, cmap='gray', vmin=0, vmax=255)
    ax3.set_title('Difference (Stars Only)', fontsize=12, fontweight='bold')
    ax3.axis('off')
    
    # Histogram comparison
    ax4 = fig.add_subplot(gs[1, 0])
    ax4.hist(img_original.flatten(), bins=50, alpha=0.5, label='With Stars', color='blue')
    ax4.hist(img_starless.flatten(), bins=50, alpha=0.5, label='Starless', color='red')
    ax4.set_xlabel('Pixel Value')
    ax4.set_ylabel('Count')
    ax4.set_title('Histogram Comparison')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    # Zoomed region comparison
    zoom_size = 256
    center_y, center_x = img_original.shape[0] // 2, img_original.shape[1] // 2
    y1, y2 = center_y - zoom_size // 2, center_y + zoom_size // 2
    x1, x2 = center_x - zoom_size // 2, center_x + zoom_size // 2
    
    ax5 = fig.add_subplot(gs[1, 1])
    ax5.imshow(img_original[y1:y2, x1:x2], cmap='gray', vmin=0, vmax=255)
    ax5.set_title('Zoomed: With Stars')
    ax5.axis('off')
    
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.imshow(img_starless[y1:y2, x1:x2], cmap='gray', vmin=0, vmax=255)
    ax6.set_title('Zoomed: Starless')
    ax6.axis('off')
    
    # Add metadata as text if available
    if metadata:
        config = metadata.get('config', {})
        star_meta = metadata.get('star_metadata', {})
        
        info_text = f"""
Configuration:
  Background: {config.get('background_type', 'N/A')}
  Complexity: {config.get('complexity', 0):.2f}
  Stars: {star_meta.get('n_stars', 'N/A')}
  PSF: {config.get('psf_type', 'N/A')}
  Seeing: {config.get('seeing_fwhm', 0):.2f} px
  Noise: {config.get('noise_type', 'N/A')}
"""
        fig.text(0.02, 0.02, info_text, fontsize=9, family='monospace',
                verticalalignment='bottom', bbox=dict(boxstyle='round', 
                facecolor='wheat', alpha=0.5))
    
    plt.suptitle(f'Training Pair: {os.path.basename(original_path)}', 
                fontsize=14, fontweight='bold')
    
    return fig


def visualize_batch_grid(train_dir, n_samples=9):
    """
    Visualize a grid of training pairs
    
    Parameters:
    -----------
    train_dir : str
        Path to training data directory
    n_samples : int
        Number of samples to show (should be perfect square)
    """
    original_dir = f"{train_dir}/synthetic/original"
    starless_dir = f"{train_dir}/synthetic/starless"
    
    # Get file list
    files = sorted([f for f in os.listdir(original_dir) if f.endswith('.tif')])
    
    # Sample random files
    if len(files) > n_samples:
        indices = np.random.choice(len(files), n_samples, replace=False)
        files = [files[i] for i in indices]
    
    # Determine grid size
    grid_size = int(np.sqrt(n_samples))
    
    # Create figure
    fig, axes = plt.subplots(grid_size, grid_size * 2, figsize=(20, 10))
    fig.suptitle('Training Data Samples (Left: With Stars, Right: Starless)', 
                fontsize=14, fontweight='bold')
    
    for idx, filename in enumerate(files[:n_samples]):
        row = idx // grid_size
        col = (idx % grid_size) * 2
        
        # Load images
        img_orig = Image.open(f"{original_dir}/{filename}")
        img_starless = Image.open(f"{starless_dir}/{filename}")
        
        # Display with stars
        axes[row, col].imshow(img_orig, cmap='gray')
        axes[row, col].set_title(f'{filename[:15]}...', fontsize=8)
        axes[row, col].axis('off')
        
        # Display starless
        axes[row, col + 1].imshow(img_starless, cmap='gray')
        axes[row, col + 1].set_title('Starless', fontsize=8)
        axes[row, col + 1].axis('off')
    
    plt.tight_layout()
    return fig


def analyze_dataset_statistics(train_dir):
    """
    Analyze statistics of the training dataset
    
    Parameters:
    -----------
    train_dir : str
        Path to training data directory
    """
    metadata_dir = f"{train_dir}/metadata"
    
    if not os.path.exists(metadata_dir):
        print("No metadata directory found!")
        return
    
    # Collect statistics
    stats = {
        'background_types': [],
        'n_stars': [],
        'complexities': [],
        'psf_types': [],
        'seeing_fwhm': [],
        'star_densities': []
    }
    
    metadata_files = [f for f in os.listdir(metadata_dir) if f.endswith('.json')]
    
    for meta_file in metadata_files:
        with open(f"{metadata_dir}/{meta_file}", 'r') as f:
            metadata = json.load(f)
            
        config = metadata.get('config', {})
        star_meta = metadata.get('star_metadata', {})
        
        stats['background_types'].append(config.get('background_type', 'unknown'))
        stats['n_stars'].append(star_meta.get('n_stars', 0))
        stats['complexities'].append(config.get('complexity', 0))
        stats['psf_types'].append(config.get('psf_type', 'unknown'))
        stats['seeing_fwhm'].append(config.get('seeing_fwhm', 0))
        stats['star_densities'].append(config.get('star_density', 'unknown'))
    
    # Create visualization
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Dataset Statistics', fontsize=14, fontweight='bold')
    
    # Background types
    ax = axes[0, 0]
    bg_types, bg_counts = np.unique(stats['background_types'], return_counts=True)
    ax.bar(bg_types, bg_counts)
    ax.set_title('Background Types')
    ax.set_ylabel('Count')
    ax.tick_params(axis='x', rotation=45)
    
    # Number of stars
    ax = axes[0, 1]
    ax.hist(stats['n_stars'], bins=20, edgecolor='black')
    ax.set_title('Star Count Distribution')
    ax.set_xlabel('Number of Stars')
    ax.set_ylabel('Count')
    ax.axvline(np.mean(stats['n_stars']), color='red', linestyle='--', 
              label=f'Mean: {np.mean(stats["n_stars"]):.0f}')
    ax.legend()
    
    # Complexity
    ax = axes[0, 2]
    ax.hist(stats['complexities'], bins=20, edgecolor='black')
    ax.set_title('Complexity Distribution')
    ax.set_xlabel('Complexity')
    ax.set_ylabel('Count')
    
    # PSF types
    ax = axes[1, 0]
    psf_types, psf_counts = np.unique(stats['psf_types'], return_counts=True)
    ax.bar(psf_types, psf_counts)
    ax.set_title('PSF Types')
    ax.set_ylabel('Count')
    
    # Seeing FWHM
    ax = axes[1, 1]
    ax.hist(stats['seeing_fwhm'], bins=20, edgecolor='black')
    ax.set_title('Seeing FWHM Distribution')
    ax.set_xlabel('FWHM (pixels)')
    ax.set_ylabel('Count')
    ax.axvline(np.mean(stats['seeing_fwhm']), color='red', linestyle='--',
              label=f'Mean: {np.mean(stats["seeing_fwhm"]):.2f} px')
    ax.legend()
    
    # Star densities
    ax = axes[1, 2]
    dens_types, dens_counts = np.unique(stats['star_densities'], return_counts=True)
    ax.bar(dens_types, dens_counts)
    ax.set_title('Star Densities')
    ax.set_ylabel('Count')
    
    plt.tight_layout()
    
    # Print summary
    print("\n" + "="*50)
    print("DATASET SUMMARY")
    print("="*50)
    print(f"Total images: {len(metadata_files)}")
    print(f"\nBackground types: {dict(zip(*np.unique(stats['background_types'], return_counts=True)))}")
    print(f"PSF types: {dict(zip(*np.unique(stats['psf_types'], return_counts=True)))}")
    print(f"Star densities: {dict(zip(*np.unique(stats['star_densities'], return_counts=True)))}")
    print(f"\nStar count: mean={np.mean(stats['n_stars']):.0f}, std={np.std(stats['n_stars']):.0f}")
    print(f"Complexity: mean={np.mean(stats['complexities']):.2f}, std={np.std(stats['complexities']):.2f}")
    print(f"Seeing FWHM: mean={np.mean(stats['seeing_fwhm']):.2f}, std={np.std(stats['seeing_fwhm']):.2f}")
    print("="*50 + "\n")
    
    return fig, stats


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Visualize StarNet training data')
    parser.add_argument('--train_dir', type=str, default='train',
                       help='Path to training data directory')
    parser.add_argument('--mode', type=str, choices=['single', 'grid', 'stats'], 
                       default='stats',
                       help='Visualization mode')
    parser.add_argument('--file', type=str, default=None,
                       help='Specific file to visualize (for single mode)')
    parser.add_argument('--n_samples', type=int, default=9,
                       help='Number of samples for grid mode')
    
    args = parser.parse_args()
    
    if args.mode == 'single':
        if not args.file:
            print("Please specify --file for single mode")
        else:
            original_path = f"{args.train_dir}/synthetic/original/{args.file}"
            starless_path = f"{args.train_dir}/synthetic/starless/{args.file}"
            metadata_path = f"{args.train_dir}/metadata/{args.file.replace('.tif', '.json')}"
            
            fig = visualize_training_pair(original_path, starless_path, metadata_path)
            plt.show()
            
    elif args.mode == 'grid':
        fig = visualize_batch_grid(args.train_dir, args.n_samples)
        plt.show()
        
    elif args.mode == 'stats':
        fig, stats = analyze_dataset_statistics(args.train_dir)
        plt.show()
