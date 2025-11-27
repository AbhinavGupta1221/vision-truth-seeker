# DeepFake Detection Dataset Guide

## Quick Start

Your project now has a comprehensive dataset collection and preprocessing system! Here's how to get started:

### 1. Create Dataset Structure

```bash
python dataset_collector.py --create-structure
```

This creates the dataset directory structure:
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

### 2. List Available Datasets

```bash
python dataset_collector.py --list
```

This shows you all available public datasets you can download.

### 3. Download Datasets

#### Option A: Kaggle Datasets (Recommended for Beginners)

**DFDC Preview Dataset** (Free, ~5GB):
1. Install Kaggle API:
   ```bash
   pip install kaggle
   ```
2. Get your API credentials:
   - Go to https://www.kaggle.com/account
   - Click "Create New API Token"
   - Download `kaggle.json`
   - Place it in `~/.kaggle/kaggle.json` (Linux/Mac) or `C:\Users\<username>\.kaggle\kaggle.json` (Windows)
3. Download dataset:
   ```bash
   kaggle competitions download -c deepfake-detection-challenge
   ```
4. Extract and organize:
   ```bash
   unzip deepfake-detection-challenge.zip
   python dataset_collector.py --organize <extracted_folder>
   ```

#### Option B: Use Your Own Images

1. **Collect Real Images:**
   - Photos from your phone/camera
   - Stock photos (ensure they're authentic)
   - Public domain images
   - At least 1,000+ images recommended

2. **Collect Fake Images:**
   - AI-generated images (Midjourney, DALL-E, Stable Diffusion, etc.)
   - Deepfake images
   - Face-swapped images
   - At least 1,000+ images recommended

3. **Organize:**
   - Place real images in `dataset/train/real/`
   - Place fake images in `dataset/train/fake/`
   - Split into train/validation/test (70/15/15)

#### Option C: GitHub Datasets

**Celeb-DF** (Large scale):
```bash
# Clone the repository
git clone https://github.com/yuezunli/celeb-deepfakeforensics.git
# Follow their instructions to download the dataset
# Then organize using our script
python dataset_collector.py --organize <dataset_path>
```

**FaceForensics++**:
```bash
git clone https://github.com/ondyari/FaceForensics.git
# Follow their download instructions
python dataset_collector.py --organize <dataset_path>
```

### 4. Preprocess Dataset

```bash
python data_preprocessor.py --preprocess all
```

This will:
- Resize all images to 224x224 (standard for EfficientNet)
- Apply augmentation to training set
- Validate image integrity
- Create processed dataset in `dataset/processed/`

### 5. Train the Model

```bash
python deepfake_trainer.py
```

The model will:
- Load preprocessed images
- Train EfficientNetB3 model
- Save checkpoints
- Convert to TensorFlow.js format
- Generate training metrics

### 6. Use Feedback System

After training, collect feedback to improve:

```bash
# View feedback statistics
python feedback_system.py --stats

# Export feedback for retraining
python feedback_system.py --export feedback_training_data
```

## Dataset Requirements

### Minimum Requirements
- **Training**: 1,000 real + 1,000 fake images
- **Validation**: 200 real + 200 fake images
- **Test**: 200 real + 200 fake images

### Recommended
- **Training**: 10,000+ real + 10,000+ fake images
- **Validation**: 2,000+ real + 2,000+ fake images
- **Test**: 2,000+ real + 2,000+ fake images

### Optimal
- **Training**: 50,000+ real + 50,000+ fake images
- **Validation**: 10,000+ real + 10,000+ fake images
- **Test**: 10,000+ real + 10,000+ fake images

## Image Quality Tips

1. **Diversity**: Include various:
   - Lighting conditions
   - Angles and poses
   - Backgrounds
   - Image qualities
   - Resolutions

2. **Balance**: Keep real and fake images balanced

3. **Quality**: Higher quality images lead to better detection

4. **Format**: JPG, PNG, JPEG are all supported

## Online Dataset Sources

### Free Datasets

1. **DFDC Preview** (Kaggle)
   - Size: ~5GB
   - Images: ~5,000
   - URL: https://www.kaggle.com/c/deepfake-detection-challenge

2. **Celeb-DF** (GitHub)
   - Size: ~100GB
   - Images: ~1,000,000+
   - URL: https://github.com/yuezunli/celeb-deepfakeforensics

3. **FaceForensics++** (GitHub)
   - Size: ~1.4TB
   - Images: ~1,000,000+
   - URL: https://github.com/ondyari/FaceForensics

4. **WildDeepfake** (GitHub)
   - Size: ~10GB
   - Images: ~7,000
   - URL: https://github.com/deepfakeinthewild/deepfakes_in_the_wild

### Paid/Research Datasets

- **DFDC Full Dataset** (Facebook)
- **DeepFake-TIMIT** (Research)
- **DeeperForensics** (Research)

## Troubleshooting

### Issue: "Dataset directories not found"
**Solution**: Run `python dataset_collector.py --create-structure`

### Issue: "No images found"
**Solution**: Make sure images are in correct directories (real/ and fake/)

### Issue: "Out of memory during training"
**Solution**: 
- Reduce batch size in `deepfake_trainer.py`
- Use smaller image size (e.g., 128x128)
- Reduce number of training images

### Issue: "Model accuracy is low"
**Solution**:
- Add more training data
- Ensure balanced dataset
- Check image quality
- Try different augmentation settings

## Next Steps

1. **Start Small**: Begin with 1,000-2,000 images
2. **Train Model**: Run training script
3. **Test**: Use your own photos to test
4. **Collect Feedback**: Use feedback system
5. **Improve**: Add more data and retrain
6. **Iterate**: Repeat until satisfied

## Support

For issues or questions:
- Check the main README.md
- Review dataset_collector.py help: `python dataset_collector.py --help`
- Review data_preprocessor.py help: `python data_preprocessor.py --help`

Good luck with your deepfake detection model! 🚀

