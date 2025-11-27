#!/usr/bin/env python3
"""
Data Preprocessor for DeepFake Detection
Preprocesses images for training: resizing, augmentation, normalization
"""

import os
import cv2
import numpy as np
from pathlib import Path
from PIL import Image
import json
from typing import List, Tuple
from tqdm import tqdm

class DataPreprocessor:
    """Preprocesses images for deepfake detection training"""
    
    def __init__(self, dataset_dir: str = "dataset", output_size: Tuple[int, int] = (224, 224)):
        self.dataset_dir = Path(dataset_dir)
        self.output_size = output_size
        self.processed_dir = self.dataset_dir / "processed"
        self.processed_dir.mkdir(exist_ok=True)
    
    def preprocess_image(self, image_path: Path, output_path: Path, augment: bool = False):
        """Preprocess a single image"""
        try:
            # Read image
            img = cv2.imread(str(image_path))
            if img is None:
                return False
            
            # Convert BGR to RGB
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            # Resize to target size
            img = cv2.resize(img, self.output_size, interpolation=cv2.INTER_AREA)
            
            # Apply augmentation if needed
            if augment:
                img = self.apply_augmentation(img)
            
            # Save processed image
            img_pil = Image.fromarray(img)
            img_pil.save(output_path, quality=95)
            
            return True
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return False
    
    def apply_augmentation(self, img: np.ndarray) -> np.ndarray:
        """Apply random augmentation to image"""
        # Random horizontal flip
        if np.random.random() > 0.5:
            img = cv2.flip(img, 1)
        
        # Random brightness adjustment
        if np.random.random() > 0.5:
            brightness = np.random.uniform(0.8, 1.2)
            img = cv2.convertScaleAbs(img, alpha=1, beta=(brightness - 1) * 50)
        
        # Random contrast adjustment
        if np.random.random() > 0.5:
            contrast = np.random.uniform(0.8, 1.2)
            img = cv2.convertScaleAbs(img, alpha=contrast, beta=0)
        
        return img
    
    def preprocess_dataset(self, split: str = "all", augment_train: bool = True):
        """Preprocess entire dataset"""
        splits = ["train", "validation", "test"] if split == "all" else [split]
        
        print(f"\n🔄 Preprocessing dataset (size: {self.output_size})...")
        
        for split_name in splits:
            split_dir = self.dataset_dir / split_name
            output_split_dir = self.processed_dir / split_name
            
            for class_name in ["real", "fake"]:
                input_class_dir = split_dir / class_name
                output_class_dir = output_split_dir / class_name
                output_class_dir.mkdir(parents=True, exist_ok=True)
                
                if not input_class_dir.exists():
                    print(f"⚠️  {input_class_dir} does not exist, skipping...")
                    continue
                
                image_files = list(input_class_dir.glob("*.jpg")) + \
                             list(input_class_dir.glob("*.jpeg")) + \
                             list(input_class_dir.glob("*.png"))
                
                print(f"\nProcessing {split_name}/{class_name}: {len(image_files)} images")
                
                should_augment = augment_train and split_name == "train"
                
                success_count = 0
                for img_path in tqdm(image_files, desc=f"{split_name}/{class_name}"):
                    output_path = output_class_dir / img_path.name
                    if self.preprocess_image(img_path, output_path, augment=should_augment):
                        success_count += 1
                
                print(f"✓ Processed {success_count}/{len(image_files)} images")
        
        print("\n✓ Preprocessing complete!")
        self.print_preprocessing_stats()
    
    def print_preprocessing_stats(self):
        """Print statistics about preprocessed dataset"""
        print("\n" + "="*70)
        print("PREPROCESSED DATASET STATISTICS")
        print("="*70 + "\n")
        
        for split_name in ["train", "validation", "test"]:
            split_dir = self.processed_dir / split_name
            if not split_dir.exists():
                continue
            
            real_count = len(list((split_dir / "real").glob("*"))) if (split_dir / "real").exists() else 0
            fake_count = len(list((split_dir / "fake").glob("*"))) if (split_dir / "fake").exists() else 0
            total = real_count + fake_count
            
            print(f"{split_name.capitalize()}:")
            print(f"  Real: {real_count:,} images")
            print(f"  Fake: {fake_count:,} images")
            print(f"  Total: {total:,} images")
            print()
    
    def validate_dataset(self):
        """Validate dataset integrity"""
        print("\n🔍 Validating dataset...")
        
        issues = []
        
        for split_name in ["train", "validation", "test"]:
            split_dir = self.dataset_dir / split_name
            
            for class_name in ["real", "fake"]:
                class_dir = split_dir / class_name
                
                if not class_dir.exists():
                    issues.append(f"Missing: {class_dir}")
                    continue
                
                images = list(class_dir.glob("*.jpg")) + \
                        list(class_dir.glob("*.jpeg")) + \
                        list(class_dir.glob("*.png"))
                
                if len(images) == 0:
                    issues.append(f"Empty: {class_dir}")
                
                # Check for corrupted images
                corrupted = 0
                for img_path in images[:100]:  # Sample check
                    try:
                        img = Image.open(img_path)
                        img.verify()
                    except:
                        corrupted += 1
                        issues.append(f"Corrupted: {img_path}")
                
                if corrupted > 0:
                    print(f"⚠️  Found {corrupted} potentially corrupted images in {class_dir}")
        
        if issues:
            print(f"\n⚠️  Found {len(issues)} issues:")
            for issue in issues[:10]:  # Show first 10
                print(f"  - {issue}")
            if len(issues) > 10:
                print(f"  ... and {len(issues) - 10} more")
        else:
            print("✓ Dataset validation passed!")
        
        return len(issues) == 0


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Data Preprocessor for DeepFake Detection")
    parser.add_argument("--preprocess", type=str, default="all", 
                       help="Preprocess dataset (all/train/validation/test)")
    parser.add_argument("--validate", action="store_true", 
                       help="Validate dataset integrity")
    parser.add_argument("--size", type=int, nargs=2, default=[224, 224],
                       help="Output image size (default: 224 224)")
    parser.add_argument("--no-augment", action="store_true",
                       help="Disable augmentation for training set")
    
    args = parser.parse_args()
    
    preprocessor = DataPreprocessor(
        dataset_dir="dataset",
        output_size=tuple(args.size)
    )
    
    if args.validate:
        preprocessor.validate_dataset()
    else:
        preprocessor.preprocess_dataset(
            split=args.preprocess,
            augment_train=not args.no_augment
        )


if __name__ == "__main__":
    main()

