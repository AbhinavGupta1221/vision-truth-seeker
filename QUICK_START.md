# Quick Start Guide - DeepFake Detection Project

## 🚀 Get Started in 5 Steps

### Step 1: Fix False Positive Issue ✅
**DONE!** I've already fixed the false positive issue. Your real photos should now be correctly identified as authentic.

**What was fixed:**
- Reduced aggressive heuristics
- Increased base authenticity score (85 instead of 70)
- Made detection more conservative (requires stronger evidence)
- Only flags images with multiple suspicious indicators

### Step 2: Install Python Dependencies

```bash
cd vision-truth-seeker-main
pip install -r src/requirements.txt
```

Or install individually:
```bash
pip install numpy tensorflow matplotlib scikit-learn seaborn tensorflowjs opencv-python Pillow tqdm requests
```

### Step 3: Create Dataset Structure

```bash
python dataset_collector.py --create-structure
```

This creates:
```
dataset/
├── train/
│   ├── real/
│   └── fake/
├── validation/
│   ├── real/
│   └── fake/
└── test/
    ├── real/
    └── fake/
```

### Step 4: Add Your Images

**Option A: Use Your Own Images (Quick Start)**
1. Copy your real photos to `dataset/train/real/`
2. Copy AI-generated/fake images to `dataset/train/fake/`
3. Start with at least 100-200 images each

**Option B: Download Public Dataset (Better Results)**
```bash
# List available datasets
python dataset_collector.py --list

# Follow instructions to download from Kaggle
# Then organize:
python dataset_collector.py --organize <downloaded_folder>
```

See `DATASET_GUIDE.md` for detailed instructions.

### Step 5: Preprocess and Train

```bash
# Preprocess images (resize, validate)
python data_preprocessor.py --preprocess all

# Train the model
python deepfake_trainer.py --use-processed
```

## 📊 What You Get

After training, you'll have:
- ✅ Trained model (`deepfake_detector_model.h5`)
- ✅ TensorFlow.js model (ready for web app)
- ✅ Training metrics and graphs
- ✅ Model checkpoints

## 🔧 Using the Trained Model

1. **Copy model to web app:**
   ```bash
   cp -r models/deepfake_detector_model public/models/
   ```

2. **Update analysis to use model:**
   - The model will automatically load if available
   - Falls back to heuristic analysis if model not found

## 🎯 Testing Your Model

1. Start the web app:
   ```bash
   npm run dev
   ```

2. Upload your own photo (should show "Likely Authentic")
3. Upload an AI-generated image (should show "Potentially AI-Generated")

## 📈 Improving Accuracy

### Collect More Data
- More images = better accuracy
- Aim for 1,000+ real + 1,000+ fake images minimum
- 10,000+ each for excellent results

### Use Feedback System
```bash
# View feedback statistics
python feedback_system.py --stats

# Export feedback for retraining
python feedback_system.py --export feedback_data
```

### Retrain with More Data
- Add more images to dataset
- Preprocess again
- Retrain the model

## 🐛 Troubleshooting

### "Dataset directories not found"
```bash
python dataset_collector.py --create-structure
```

### "No images found"
- Make sure images are in `dataset/train/real/` and `dataset/train/fake/`
- Supported formats: JPG, PNG, JPEG

### "Out of memory"
- Reduce batch size: `python deepfake_trainer.py --batch-size 8`
- Use smaller images: `python deepfake_trainer.py --img-size 128 128`

### Model still shows false positives
- Add more real images to training set
- Ensure balanced dataset (equal real/fake)
- Check image quality

## 📚 Next Steps

1. **Read `DATASET_GUIDE.md`** for detailed dataset instructions
2. **Check `README.md`** for project overview
3. **Explore online datasets** (Kaggle, GitHub)
4. **Collect feedback** and improve model

## 💡 Tips

- Start small (100-200 images) to test the pipeline
- Gradually add more images
- Use diverse images (different lighting, angles, etc.)
- Keep real and fake images balanced
- Monitor training accuracy and adjust

## 🎉 You're Ready!

Your project is now set up with:
- ✅ Fixed false positive detection
- ✅ Dataset collection system
- ✅ Data preprocessing pipeline
- ✅ Model training script
- ✅ Feedback system for continuous learning

Start with Step 3 and you'll have a working model soon! 🚀

