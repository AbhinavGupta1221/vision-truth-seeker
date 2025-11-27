#!/usr/bin/env python3
"""
Feedback System for Continuous Learning
Allows users to provide feedback on predictions to improve the model
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import hashlib

class FeedbackSystem:
    """Manages user feedback for continuous model improvement"""
    
    def __init__(self, feedback_dir: str = "feedback"):
        self.feedback_dir = Path(feedback_dir)
        self.feedback_dir.mkdir(exist_ok=True)
        self.feedback_file = self.feedback_dir / "feedback.json"
        self.feedback_data = self.load_feedback()
    
    def load_feedback(self) -> List[Dict]:
        """Load existing feedback data"""
        if self.feedback_file.exists():
            try:
                with open(self.feedback_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_feedback(self):
        """Save feedback data to file"""
        with open(self.feedback_file, 'w') as f:
            json.dump(self.feedback_data, f, indent=2)
    
    def add_feedback(
        self,
        image_hash: str,
        predicted_label: str,
        actual_label: str,
        confidence: float,
        image_path: Optional[str] = None,
        metadata: Optional[Dict] = None
    ):
        """Add feedback entry"""
        feedback_entry = {
            "timestamp": datetime.now().isoformat(),
            "image_hash": image_hash,
            "predicted_label": predicted_label,
            "actual_label": actual_label,
            "confidence": confidence,
            "correct": predicted_label == actual_label,
            "image_path": image_path,
            "metadata": metadata or {}
        }
        
        self.feedback_data.append(feedback_entry)
        self.save_feedback()
        
        return feedback_entry
    
    def get_feedback_stats(self) -> Dict:
        """Get statistics about feedback"""
        if not self.feedback_data:
            return {
                "total": 0,
                "correct": 0,
                "incorrect": 0,
                "accuracy": 0.0
            }
        
        total = len(self.feedback_data)
        correct = sum(1 for entry in self.feedback_data if entry.get("correct", False))
        incorrect = total - correct
        accuracy = (correct / total) * 100 if total > 0 else 0.0
        
        return {
            "total": total,
            "correct": correct,
            "incorrect": incorrect,
            "accuracy": accuracy
        }
    
    def get_incorrect_predictions(self) -> List[Dict]:
        """Get all incorrect predictions for review"""
        return [entry for entry in self.feedback_data if not entry.get("correct", True)]
    
    def export_for_training(self, output_dir: str = "feedback_training_data"):
        """Export feedback data for training"""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        # Separate correct and incorrect predictions
        correct_dir = output_path / "correct"
        incorrect_dir = output_path / "incorrect"
        correct_dir.mkdir(exist_ok=True)
        incorrect_dir.mkdir(exist_ok=True)
        
        for entry in self.feedback_data:
            if entry.get("image_path") and os.path.exists(entry["image_path"]):
                target_dir = correct_dir if entry.get("correct") else incorrect_dir
                # Copy image to appropriate directory
                import shutil
                dest = target_dir / os.path.basename(entry["image_path"])
                if not dest.exists():
                    shutil.copy2(entry["image_path"], dest)
        
        # Export metadata
        metadata_file = output_path / "feedback_metadata.json"
        with open(metadata_file, 'w') as f:
            json.dump(self.feedback_data, f, indent=2)
        
        print(f"✓ Exported feedback data to {output_dir}")
        print(f"  Correct predictions: {len(list(correct_dir.glob('*')))}")
        print(f"  Incorrect predictions: {len(list(incorrect_dir.glob('*')))}")
    
    def print_stats(self):
        """Print feedback statistics"""
        stats = self.get_feedback_stats()
        
        print("\n" + "="*70)
        print("FEEDBACK STATISTICS")
        print("="*70 + "\n")
        
        print(f"Total Feedback Entries: {stats['total']}")
        print(f"Correct Predictions: {stats['correct']}")
        print(f"Incorrect Predictions: {stats['incorrect']}")
        print(f"Accuracy: {stats['accuracy']:.2f}%")
        
        if stats['incorrect'] > 0:
            print(f"\n⚠️  {stats['incorrect']} incorrect predictions need review")
            print("   Run: python feedback_system.py --export to export for training")


def hash_image(image_path: str) -> str:
    """Generate hash for image"""
    import hashlib
    with open(image_path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Feedback System for DeepFake Detection")
    parser.add_argument("--stats", action="store_true", help="Show feedback statistics")
    parser.add_argument("--export", type=str, help="Export feedback data for training")
    parser.add_argument("--add", nargs=5, metavar=("IMAGE", "PREDICTED", "ACTUAL", "CONFIDENCE", "PATH"),
                       help="Add feedback entry")
    
    args = parser.parse_args()
    
    feedback_system = FeedbackSystem()
    
    if args.stats:
        feedback_system.print_stats()
    elif args.export:
        feedback_system.export_for_training(args.export)
    elif args.add:
        image_hash, predicted, actual, confidence, image_path = args.add
        feedback_system.add_feedback(
            image_hash=image_hash,
            predicted_label=predicted,
            actual_label=actual,
            confidence=float(confidence),
            image_path=image_path
        )
        print("✓ Feedback added successfully")
    else:
        print("Feedback System for DeepFake Detection")
        print("="*50)
        print("\nUsage:")
        print("  python feedback_system.py --stats              # Show statistics")
        print("  python feedback_system.py --export <dir>       # Export for training")
        print("  python feedback_system.py --add <args>         # Add feedback")


if __name__ == "__main__":
    main()

