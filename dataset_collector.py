#!/usr/bin/env python3
"""
Dataset Collector and Preprocessor for DeepFake Detection
This script helps collect and preprocess datasets from various sources
"""

import os
import requests
import zipfile
import shutil
from pathlib import Path
import json
from typing import List, Dict
import hashlib

class DatasetCollector:
    """Collects and preprocesses datasets for deepfake detection"""
    
    def __init__(self, dataset_dir: str = "dataset"):
        self.dataset_dir = Path(dataset_dir)
        self.dataset_dir.mkdir(exist_ok=True)
        
        # Dataset structure
        self.train_dir = self.dataset_dir / "train"
        self.validation_dir = self.dataset_dir / "validation"
        self.test_dir = self.dataset_dir / "test"
        
        # Create directories
        for split_dir in [self.train_dir, self.validation_dir, self.test_dir]:
            for class_dir in ["real", "fake"]:
                (split_dir / class_dir).mkdir(parents=True, exist_ok=True)
    
    def get_available_datasets(self) -> Dict[str, Dict]:
        """Returns information about available datasets"""
        return {
            "celeb_df": {
                "name": "Celeb-DF",
                "description": "Large-scale Celebrities DeepFake Dataset",
                "url": "https://github.com/yuezunli/celeb-deepfakeforensics",
                "type": "github",
                "size": "~100GB",
                "real_images": "~590,000",
                "fake_images": "~563,000"
            },
            "dfdc": {
                "name": "DFDC Preview",
                "description": "Deepfake Detection Challenge Preview Dataset",
                "url": "https://www.kaggle.com/c/deepfake-detection-challenge",
                "type": "kaggle",
                "size": "~5GB",
                "real_images": "~1,000",
                "fake_images": "~4,000"
            },
            "faceforensics": {
                "name": "FaceForensics++",
                "description": "FaceForensics++ Dataset",
                "url": "https://github.com/ondyari/FaceForensics",
                "type": "github",
                "size": "~1.4TB",
                "real_images": "~1,000",
                "fake_images": "~4,000"
            },
            "wilddeepfake": {
                "name": "WildDeepfake",
                "description": "WildDeepfake Dataset",
                "url": "https://github.com/deepfakeinthewild/deepfakes_in_the_wild",
                "type": "github",
                "size": "~10GB",
                "real_images": "~3,500",
                "fake_images": "~3,500"
            }
        }
    
    def print_dataset_info(self):
        """Prints information about available datasets"""
        print("\n" + "="*70)
        print("AVAILABLE DEEPFAKE DETECTION DATASETS")
        print("="*70 + "\n")
        
        datasets = self.get_available_datasets()
        for key, info in datasets.items():
            print(f"📦 {info['name']}")
            print(f"   Description: {info['description']}")
            print(f"   URL: {info['url']}")
            print(f"   Type: {info['type']}")
            print(f"   Size: {info['size']}")
            print(f"   Real Images: {info['real_images']}")
            print(f"   Fake Images: {info['fake_images']}")
            print()
    
    def download_kaggle_dataset(self, dataset_name: str, output_dir: str = None):
        """Instructions for downloading Kaggle datasets"""
        print(f"\n📥 To download {dataset_name} from Kaggle:")
        print("1. Install Kaggle API: pip install kaggle")
        print("2. Get your API credentials from: https://www.kaggle.com/account")
        print("3. Place kaggle.json in ~/.kaggle/")
        print("4. Run: kaggle competitions download -c deepfake-detection-challenge")
        print("5. Extract the dataset to the dataset directory")
        print("\nFor DFDC Preview:")
        print("   kaggle datasets download -d deepfake-detection-challenge")
    
    def download_from_url(self, url: str, output_path: str):
        """Download file from URL"""
        print(f"Downloading from {url}...")
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"\rProgress: {percent:.1f}%", end='')
        
        print(f"\n✓ Downloaded to {output_path}")
    
    def organize_dataset(self, source_dir: str, split_ratios: tuple = (0.7, 0.15, 0.15)):
        """Organize dataset into train/validation/test splits"""
        source_path = Path(source_dir)
        train_ratio, val_ratio, test_ratio = split_ratios
        
        print(f"\n📁 Organizing dataset from {source_dir}...")
        
        # Count files
        real_files = list((source_path / "real").glob("*"))
        fake_files = list((source_path / "fake").glob("*"))
        
        print(f"Found {len(real_files)} real images and {len(fake_files)} fake images")
        
        # Split real images
        real_train = int(len(real_files) * train_ratio)
        real_val = int(len(real_files) * val_ratio)
        
        for i, file in enumerate(real_files):
            if i < real_train:
                dest = self.train_dir / "real" / file.name
            elif i < real_train + real_val:
                dest = self.validation_dir / "real" / file.name
            else:
                dest = self.test_dir / "real" / file.name
            
            if not dest.exists():
                shutil.copy2(file, dest)
        
        # Split fake images
        fake_train = int(len(fake_files) * train_ratio)
        fake_val = int(len(fake_files) * val_ratio)
        
        for i, file in enumerate(fake_files):
            if i < fake_train:
                dest = self.train_dir / "fake" / file.name
            elif i < fake_train + fake_val:
                dest = self.validation_dir / "fake" / file.name
            else:
                dest = self.test_dir / "fake" / file.name
            
            if not dest.exists():
                shutil.copy2(file, dest)
        
        print("✓ Dataset organized successfully!")
        self.print_dataset_stats()
    
    def print_dataset_stats(self):
        """Print statistics about the current dataset"""
        print("\n" + "="*70)
        print("DATASET STATISTICS")
        print("="*70 + "\n")
        
        for split_name, split_dir in [
            ("Training", self.train_dir),
            ("Validation", self.validation_dir),
            ("Test", self.test_dir)
        ]:
            real_count = len(list((split_dir / "real").glob("*")))
            fake_count = len(list((split_dir / "fake").glob("*")))
            total = real_count + fake_count
            
            print(f"{split_name}:")
            print(f"  Real: {real_count:,} images")
            print(f"  Fake: {fake_count:,} images")
            print(f"  Total: {total:,} images")
            print()
    
    def create_sample_dataset_structure(self):
        """Create sample dataset structure with instructions"""
        readme_path = self.dataset_dir / "README.md"
        readme_content = """# DeepFake Detection Dataset

## Dataset Structure

```
dataset/
├── train/
│   ├── real/     (Place real/authentic images here)
│   └── fake/     (Place fake/AI-generated images here)
├── validation/
│   ├── real/
│   └── fake/
└── test/
    ├── real/
    └── fake/
```

## How to Prepare Your Dataset

### Option 1: Use Your Own Images
1. Collect real photos (from your camera, phone, etc.)
2. Collect fake/AI-generated images (from AI tools, deepfake generators, etc.)
3. Organize them into the above structure
4. Run: `python dataset_collector.py --organize`

### Option 2: Download Public Datasets
1. Run: `python dataset_collector.py --list` to see available datasets
2. Follow instructions to download from Kaggle, GitHub, etc.
3. Extract and organize using: `python dataset_collector.py --organize <source_dir>`

### Option 3: Use Sample Images
- Start with a small set of images (100+ real, 100+ fake)
- Gradually add more images to improve accuracy
- The model will learn better with more diverse data

## Recommended Dataset Sizes

- **Minimum**: 1,000 real + 1,000 fake images
- **Good**: 10,000 real + 10,000 fake images
- **Excellent**: 50,000+ real + 50,000+ fake images

## Image Requirements

- Format: JPG, PNG, or other common formats
- Size: Any size (will be resized during training)
- Quality: Higher quality images lead to better detection
- Diversity: Include various lighting, angles, backgrounds
"""
        
        with open(readme_path, 'w') as f:
            f.write(readme_content)
        
        print(f"✓ Created dataset structure and README at {self.dataset_dir}")
        print(f"  See {readme_path} for instructions")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Dataset Collector for DeepFake Detection")
    parser.add_argument("--list", action="store_true", help="List available datasets")
    parser.add_argument("--create-structure", action="store_true", help="Create dataset structure")
    parser.add_argument("--organize", type=str, help="Organize dataset from source directory")
    parser.add_argument("--stats", action="store_true", help="Show dataset statistics")
    
    args = parser.parse_args()
    
    collector = DatasetCollector()
    
    if args.list:
        collector.print_dataset_info()
        collector.download_kaggle_dataset("DFDC")
    elif args.create_structure:
        collector.create_sample_dataset_structure()
    elif args.organize:
        collector.organize_dataset(args.organize)
    elif args.stats:
        collector.print_dataset_stats()
    else:
        print("DeepFake Detection Dataset Collector")
        print("="*50)
        print("\nUsage:")
        print("  python dataset_collector.py --list              # List available datasets")
        print("  python dataset_collector.py --create-structure  # Create dataset structure")
        print("  python dataset_collector.py --organize <dir>     # Organize dataset")
        print("  python dataset_collector.py --stats              # Show statistics")
        print("\nFor more information, see dataset/README.md")


if __name__ == "__main__":
    main()

