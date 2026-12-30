Traffic-Vehicle-Classification/
│
├── dataset/
│   ├── train/
│   ├── test/
│   └── unclean/
│
├── notebooks/
│
├── src/
│
├── models/
│
├── reports/
│
├── predict.py
├── requirements.txt
└── README.md
Project structure 


# Data Audit


##  what does audit.py to do?
audit figure out image number of each class in train,test....

classes are balanced   but motavazen doesn't 
because we still don't check bad or fraud image and duplicates 
========================================
Split: train                                                         
========================================    
ambulance : 50
autobus : 50                                             
kamyun : 50
kamyunet : 50
minibus : 50
savari : 50
taxi : 50
vanet : 50
----------------------------------------
Total: 400

========================================
Split: test
========================================
ambulance : 50
autobus : 50
kamyun : 50
kamyunet : 50
minibus : 50
savari : 50
taxi : 50
vanet : 50
----------------------------------------
Total: 400

========================================
Split: unclean
========================================
ambulance : 50
autobus : 50
kamyun : 50
kamyunet : 50
minibus : 50
neysan : 50
savari : 50
taxi : 50
vanet : 50
----------------------------------------
Total: 450




# Data Integrity Check
All images in the three dataset splits were checked using the Python Pillow library.

The Image.open() and Image.verify() methods were used to verify that image files could be opened and
 that their internal ((structure)) was 
Checking: train
Healthy images: 400
Corrupted images:  0

Checking: test
Healthy images: 400
Corrupted images: 0

Checking: unclean
Healthy images: 450
Corrupted images: 0
All 1,250 image files passed the integrity check. No corrupted images were detected, so no files needed to be removed at this stage.


### Image Dimension Analysis

The image dimensions were inspected across all three dataset splits.

The dataset contains images with different resolutions and aspect ratios. Since CNN models require consistent input dimensions when processing images in batches, resizing will be applied during preprocessing.

All images will be resized to **224 × 224 pixels** before being fed into the models.

The original image files will remain unchanged.





### Preventing dataleakage

sopuse we have two image these are same in trian and test 
this leads to data leakage 
## how do we preventing of this?

Let’s compare all the images across the three folders to see if any image is an exact duplicate.
we create hash each image   ((shenase aks)) compare hash ---> shenase


### Duplicate Detection and Label Conflict Analysis

Duplicate images were detected across the `train`, `test`, and `unclean` splits using the SHA-256 hashing algorithm.

Before calculating the hash, each image was converted to RGB format. Its dimensions and pixel data were then combined and passed to SHA-256.

This method identifies images with exactly identical decoded pixel content and dimensions, even if they have different file paths.

**Results:**

| Duplicate Location | Number of Duplicate Groups |
|---|---:|
| Train – Unclean | 16 |
| Test – Unclean | 8 |
| Train – Test | 0 |
| **Total** | **24** |

Out of the 24 duplicate groups:
- 23 groups have consistent class labels.
- 1 group contains a label conflict.

**Label Conflict:**

The following image was found in two different class folders:

```text
dataset/train/vanet/214844236.jpg
dataset/unclean/neysan/214844236.jpg
```

The same image is labeled as `vanet` in the training set and `neysan` in the unclean set.

This indicates an inconsistent class label for an identical image.

**Additional Observations:**

- 16 duplicate groups were found between `train` and `unclean`.
- 8 duplicate groups were found between `test` and `unclean`.
- No exact duplicate groups were detected directly between `train` and `test`.
- The `unclean` split was not merged into the training set.

**Conclusion:**

A total of 24 exact duplicate groups were identified across the dataset splits. One of these groups contains a label conflict between `vanet` and `neysan`.

The duplicate findings were documented for further data cleaning. No images were automatically deleted during this analysis.

The `unclean` split will remain separate from the training data to prevent unintended data leakage and preserve the original evaluation protocol.


### Image Format Analysis

The image formats were inspected using the Python Pillow library.

**Results:**

| Dataset Split | Image Format |
|---|---|
| Train | JPEG |
| Test | JPEG |
| Unclean | JPEG |

**Conclusion:**

All 1,250 images across the three dataset splits are stored in JPEG format. No other image formats were detected.


Now arter that we have to see  image with smallsize exist in dataset or not 

### Small Image Detection

Images with a width or height smaller than 100 pixels were considered potentially too small for further analysis.

**Results:**

| Dataset Split | Small Images |
|---|---:|
| Train | 0 |
| Test | 0 |
| Unclean | 0 |
| **Total** | **0** |

**Conclusion:**

No images with a width or height below 100 pixels were detected in the dataset.


Now arter that we have to check Unusual Image Dimensions

This review is important because, during resizing, images might become stretched or appear unusual, which could affect the ((quality)) and aspect ratio of the vehicle.

#    AspectRatio = Width / Hight 
threshold-->   ( aspectratio > 2 and aspectratio < 0.5)    ((Unusual))  


### Aspect Ratio Analysis

The aspect ratio of each image was calculated using:

`Aspect Ratio = Width / Height`

Images with an aspect ratio below 0.5 or above 2.0 were flagged for further inspection.

**Results:**

| Dataset Split | Unusual Images |
|---|---:|
| Train | 2 |
| Test | 1 |
| Unclean | 1 |
| **Total** | **4** |

All four flagged images belong to the `ambulance` class and have unusually tall dimensions.

**Conclusion:**

Four images were flagged for visual inspection. These images were not automatically removed because unusual aspect ratios do not necessarily indicate corrupted or invalid images.



### Class Distribution Analysis

The number of images in each class was counted across all three dataset splits.

**Results:**

- Train: 8 classes, 50 images per class (400 images).
- Test: 8 classes, 50 images per class (400 images).
- Unclean: 9 classes, 50 images per class (450 images).

The `unclean` split contains an additional class named `neysan`.

**Conclusion:**

All classes have an equal number of images within each split. Therefore, the dataset is balanced in terms of class distribution.





## Before cleaning the dataset, we need to visually inspect the four images identified during the aspect ratio stage.



### Visual Inspection of Unusual Aspect Ratios

Four images were flagged during aspect ratio analysis because their aspect ratios were below 0.5.

All four images were visually inspected.

**Results:**
- All four images belong to the `ambulance` class.
- All images contain valid ambulance photographs.
- No visual corruption or significant cropping was detected.

**Conclusion:**

All four images were retained in the dataset. No images were removed based on aspect ratio analysis.



## Data Audit and Cleaning

1. Counted the number of images in each dataset split and class.
2. Checked all images for corrupted or unreadable files using Pillow.
3. Inspected the image formats across all dataset splits.
4. Analyzed image dimensions to identify different resolutions.
5. Detected images smaller than 100 × 100 pixels.
6. Identified images with unusual aspect ratios.
7. Visually inspected the four images with unusual aspect ratios and confirmed that they were valid.
8. Analyzed class distribution and confirmed that all classes had equal numbers of images.
9. Detected duplicate images across Train, Test, and Unclean using SHA-256 hashing.
10. Identified one label conflict between the `vanet` and `neysan` classes.
11. Created a separate cleaned dataset without modifying the original dataset.
12. Excluded 24 duplicate images from the Unclean split.
13. Preserved 400 Train images, 400 Test images, and 426 Unclean images.
14. Prepared a visualization of 12 randomly selected labeled images from the cleaned training dataset.
15. Analyzed image-size distribution across the cleaned dataset (Train, Test, and Unclean) and identified 787 unique image dimensions, confirming significant variation in image resolutions. Image resizing will be applied during preprocessing to ensure consistent input dimensions for the CNN models.











## CNN Baseline

### Model Configuration

- Architecture: SimpleCNN
- Input Size: 256 × 256
- Convolutional Blocks: 2
- Optimizer: Adam
- Learning Rate: 0.001
- Loss: CrossEntropyLoss
- Batch Size: 32
- Epochs: 10
- Seed: 42

### Epoch-by-Epoch Results

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Macro P | Macro R | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4.076 | 16.2% | 2.120 | 11.2% | 1.5% | 11.2% | 2.7% |
| 2 | 1.758 | 47.2% | 1.757 | 35.0% | 39.8% | 35.0% | 31.9% |
| 3 | 1.269 | 60.0% | 1.443 | 46.2% | 43.7% | 46.2% | 43.9% |
| 4 | 0.817 | 74.1% | 1.379 | 55.0% | 66.1% | 55.0% | 51.1% |
| 5 | 0.447 | 87.5% | 1.190 | 58.8% | 67.0% | 58.8% | 59.0% |
| 6 | 0.211 | 95.9% | 1.118 | 61.3% | 60.1% | 61.3% | 60.4% |
| 7 | 0.081 | 99.4% | 1.192 | 60.0% | 62.9% | 60.0% | 61.0% |
| 8 | 0.036 | 100.0% | 1.190 | 60.0% | 60.4% | 60.0% | 59.1% |
| 9 | 0.016 | 100.0% | 1.269 | 60.0% | 61.4% | 60.0% | 59.5% |
| 10 | 0.009 | 100.0% | 1.286 | 62.5% | 65.4% | 62.5% | 62.8% |

### Best Validation Results

- Best Validation Accuracy: 62.5% (Epoch 10)
- Best Macro Precision: 67.0% (Epoch 5)
- Best Macro Recall: 62.5% (Epoch 10)
- Best Macro F1: 62.8% (Epoch 10)
- Lowest Validation Loss: 1.118 (Epoch 6)

### Overfitting Analysis

The model achieved 100% training accuracy, while validation accuracy remained at 62.5%.

Training loss continuously decreased, reaching 0.009. However, validation loss reached its minimum at Epoch 6 and increased afterward.

These results indicate clear signs of overfitting. A possible explanation is the high number of trainable parameters relative to the available training data, particularly in the fully connected layer.

This CNN will serve as the baseline for subsequent controlled experiments.




## 2. Experiment 1: Effect of Data Augmentation

The second experiment investigated whether data augmentation could improve generalization and reduce overfitting.

The CNN architecture and training configuration remained unchanged. The only intended change was applying augmentation to training images.

### Augmentation Transformations

The following transformations were applied only to training images:

- Resize(256, 256)
- RandomHorizontalFlip(p=0.5)
- RandomRotation(degrees=10)
- ToTensor()
- Normalize(mean=0.5, std=0.5)

Validation, test, and unclean images were not augmented. The original stratified 80/20 train-validation split was preserved.

### Training Configuration

| Parameter | Value |
|---|---|
| Optimizer | Adam |
| Learning Rate | 0.001 |
| Loss Function | CrossEntropyLoss |
| Batch Size | 32 |
| Epochs | 10 |
| Random Seed | 42 |
| Image Size | 256 × 256 |

### Augmentation Results

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Macro P | Macro R | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5.589 | 15.0% | 2.815 | 37.5% | 31.1% | 37.5% | 31.9% |
| 2 | 2.091 | 37.2% | 1.872 | 36.2% | 27.4% | 36.3% | 29.1% |
| 3 | 1.528 | 47.5% | 1.484 | 50.0% | 56.1% | 50.0% | 48.0% |
| 4 | 1.286 | 54.4% | 1.359 | 56.2% | 57.5% | 56.2% | 55.4% |
| 5 | 1.069 | 63.4% | 1.319 | 60.0% | 60.1% | 60.0% | 57.9% |
| 6 | 0.970 | 67.2% | 1.254 | 62.5% | 66.5% | 62.5% | 60.9% |
| 7 | 0.791 | 72.8% | 1.175 | 61.3% | 61.8% | 61.3% | 60.0% |
| 8 | 0.647 | 80.9% | 1.152 | 60.0% | 60.8% | 60.0% | 58.2% |
| 9 | 0.539 | 82.8% | 1.070 | 65.0% | 66.0% | 65.0% | 63.6% |
| 10 | 0.459 | 85.3% | 1.130 | 60.0% | 60.9% | 60.0% | 59.2% |

### Analysis

The best validation performance was achieved at Epoch 9:

- Best Validation Accuracy: 65%
- Best Validation Macro-F1: 63.6%
- Best Validation Precision: 66.0%
- Best Validation Recall: 65%
- Lowest Validation Loss: 1.070

Training accuracy reached 85.3% by Epoch 10, while validation accuracy fluctuated and decreased after Epoch 9.

This indicates that overfitting still exists, but the model shows better generalization compared with the baseline.

---

## 3. Baseline vs. Augmentation Comparison

### Best Validation Metrics

| Metric | Baseline | Augmentation |
|---|---:|---:|
| Best Val Accuracy | 62.5% | **65.0%** |
| Best Val Macro-F1 | 62.8% | **63.6%** |
| Best Val Precision | 67.0% | 66.0% |
| Best Val Recall | 62.5% | **65.0%** |
| Lowest Val Loss | 1.118 | **1.070** |

### Overfitting Comparison

| Metric | Baseline (Epoch 10) | Augmentation (Epoch 9) |
|---|---:|---:|
| Train Accuracy | 100.0% | 82.8% |
| Validation Accuracy | 62.5% | 65.0% |
| Accuracy Gap | 37.5 pp | 17.8 pp |

The accuracy gap decreased considerably after applying augmentation. This suggests that augmentation helped reduce overfitting.

However, training accuracy in the two experiments was measured on different inputs: original images in the baseline and augmented images in the second experiment. Therefore, this gap comparison should be interpreted with caution.

### Conclusion

Data augmentation improved the model's validation accuracy from 62.5% to 65% and Macro-F1 from 62.8% to 63.6%.

It also reduced the difference between training and validation accuracy, suggesting improved generalization.

Although overfitting was not completely eliminated, the results show that data augmentation had a positive effect on the SimpleCNN model.

The best checkpoint for this experiment was obtained at Epoch 9.

The next experiments will investigate the remaining regularization and model configuration factors while keeping the experimental comparisons controlled.






## 4. Dropout Experiments

Both experiments were performed using the original dataset without Data Augmentation.

### Dropout = 0.3

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Precision | Recall | F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.596 | 19.7% | 2.086 | 20.0% | 32.0% | 20.0% | 15.6% |
| 2 | 1.762 | 44.1% | 1.713 | 38.8% | 42.9% | 38.8% | 33.7% |
| 3 | 1.248 | 61.9% | 1.425 | 55.0% | 59.0% | 55.0% | 55.3% |
| 4 | 0.758 | 77.2% | 1.291 | 57.5% | 58.4% | 57.5% | 56.4% |
| 5 | 0.418 | 87.5% | 1.313 | 58.8% | 60.0% | 58.7% | 58.1% |
| 6 | 0.195 | 96.9% | 1.235 | 58.8% | 59.1% | 58.8% | 58.5% |
| 7 | 0.080 | 99.1% | 1.296 | 57.5% | 60.2% | 57.5% | 57.8% |
| 8 | 0.033 | 100.0% | 1.304 | 63.7% | 60.5% | 63.7% | 61.4% |
| 9 | 0.017 | 100.0% | 1.382 | 61.3% | 63.2% | 61.3% | 61.2% |
| 10 | 0.011 | 100.0% | 1.336 | 60.0% | 60.1% | 60.0% | 59.0% |

**Best results:**
- Best Validation Accuracy: 63.7% (Epoch 8)
- Best Macro-F1: 61.4% (Epoch 8)
- Best Macro Precision: 63.2% (Epoch 9)
- Best Macro Recall: 63.7% (Epoch 8)
- Lowest Validation Loss: 1.235 (Epoch 6)

### Dropout = 0.5

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Precision | Recall | F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.199 | 20.0% | 2.047 | 17.5% | 18.3% | 17.5% | 11.0% |
| 2 | 1.730 | 45.0% | 1.660 | 41.2% | 39.7% | 41.2% | 38.0% |
| 3 | 1.214 | 60.6% | 1.388 | 50.0% | 52.0% | 50.0% | 50.3% |
| 4 | 0.742 | 76.2% | 1.295 | 53.8% | 57.0% | 53.8% | 54.5% |
| 5 | 0.405 | 89.4% | 1.297 | 65.0% | 66.2% | 65.0% | 64.1% |
| 6 | 0.212 | 96.6% | 1.271 | 55.0% | 59.4% | 55.0% | 56.3% |
| 7 | 0.088 | 99.1% | 1.226 | 60.0% | 60.9% | 60.0% | 59.5% |
| 8 | 0.041 | 100.0% | 1.305 | 58.8% | 59.3% | 58.7% | 58.5% |
| 9 | 0.026 | 100.0% | 1.409 | 60.0% | 63.5% | 60.0% | 60.3% |
| 10 | 0.011 | 100.0% | 1.330 | 60.0% | 60.8% | 60.0% | 59.4% |

**Best results:**
- Best Validation Accuracy: 65.0% (Epoch 5)
- Best Macro-F1: 64.1% (Epoch 5)
- Best Macro Precision: 66.2% (Epoch 5)
- Best Macro Recall: 65.0% (Epoch 5)
- Lowest Validation Loss: 1.226 (Epoch 7)

### Comparison: Dropout 0.3 vs. Dropout 0.5

| Metric | Dropout 0.3 | Dropout 0.5 | Better |
|---|---:|---:|---|
| Best Val Accuracy | 63.7% | 65.0% | 0.5 |
| Best Macro-F1 | 61.4% | 64.1% | 0.5 |
| Best Precision | 63.2% | 66.2% | 0.5 |
| Best Recall | 63.7% | 65.0% | 0.5 |
| Lowest Val Loss | 1.235 | 1.226 | 0.5 |

**Analysis:**

Dropout with p=0.5 performed better than p=0.3 across all reported best validation metrics. It achieved 65.0% validation accuracy and 64.1% Macro-F1 at Epoch 5.

However, both models eventually reached 100% training accuracy, indicating that overfitting was not completely eliminated.

Compared with the Data Augmentation experiment, Dropout 0.5 achieved the same best validation accuracy (65.0%), while Data Augmentation had a lower training accuracy at its best epoch (82.8%). This suggests that Data Augmentation helped control the gap between training and validation performance more effectively in these experiments.


### Comparison of Dropout Experiments

Three configurations were evaluated using the original dataset without Data Augmentation: Dropout p=0, p=0.3, and p=0.5.

| Metric | p=0 (Baseline) | p=0.3 | p=0.5 |
|---|---:|---:|---:|
| Best Val Accuracy | 62.5% | 63.7% | **65.0%** |
| Best Macro-F1 | 62.8% | 61.4% | **64.1%** |
| Best Precision | **67.0%** | 63.2% | 66.2% |
| Best Recall | 62.5% | 63.7% | **65.0%** |
| Lowest Val Loss | **1.118** | 1.235 | 1.226 |

**Analysis:**

Dropout p=0.5 achieved the best validation accuracy, Macro-F1, and recall among the three configurations. It improved validation accuracy from 62.5% in the baseline model to 65.0%.

Although p=0.3 provided a small improvement in validation accuracy, its Macro-F1 score was lower than the baseline. The p=0.5 configuration showed the strongest overall validation performance.

However, the baseline achieved the lowest validation loss, and Dropout did not completely eliminate overfitting. Therefore, p=0.5 was the best configuration based on validation accuracy and Macro-F1, but not every metric improved.







## 4. Pooling Comparison: MaxPool vs. AvgPool

In this experiment, MaxPool and AvgPool were compared while keeping the other training conditions unchanged. Both models were trained for 10 epochs using the same dataset split and training settings, without data augmentation or dropout.

### 4.1 MaxPool Results

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Macro P | Macro R | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4.076 | 16.2% | 2.120 | 11.2% | 1.5% | 11.2% | 2.7% |
| 2 | 1.758 | 47.2% | 1.757 | 35.0% | 39.8% | 35.0% | 31.9% |
| 3 | 1.269 | 60.0% | 1.443 | 46.2% | 43.7% | 46.2% | 43.9% |
| 4 | 0.817 | 74.1% | 1.379 | 55.0% | 66.1% | 55.0% | 51.1% |
| 5 | 0.447 | 87.5% | 1.190 | 58.8% | 67.0% | 58.8% | 59.0% |
| 6 | 0.211 | 95.9% | 1.118 | 61.3% | 60.1% | 61.3% | 60.4% |
| 7 | 0.081 | 99.4% | 1.192 | 60.0% | 62.9% | 60.0% | 61.0% |
| 8 | 0.036 | 100.0% | 1.190 | 60.0% | 60.4% | 60.0% | 59.1% |
| 9 | 0.016 | 100.0% | 1.269 | 60.0% | 61.4% | 60.0% | 59.5% |
| 10 | 0.009 | 100.0% | 1.286 | 62.5% | 65.4% | 62.5% | 62.8% |

### 4.2 AvgPool Results

| Epoch | Train Loss | Train Acc | Val Loss | Val Acc | Macro P | Macro R | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.424 | 20.6% | 2.025 | 21.2% | 36.1% | 21.3% | 17.7% |
| 2 | 1.722 | 40.6% | 1.681 | 47.5% | 43.8% | 47.5% | 44.9% |
| 3 | 1.241 | 59.7% | 1.363 | 55.0% | 56.9% | 55.0% | 53.0% |
| 4 | 0.800 | 74.7% | 1.312 | 56.2% | 70.7% | 56.2% | 52.3% |
| 5 | 0.513 | 83.8% | 1.102 | 61.3% | 60.3% | 61.3% | 60.2% |
| 6 | 0.284 | 94.7% | 1.077 | 60.0% | 62.1% | 60.0% | 60.3% |
| 7 | 0.131 | 98.4% | 1.239 | 63.7% | 61.5% | 63.7% | 61.9% |
| 8 | 0.062 | 99.7% | 1.293 | 63.7% | 65.0% | 63.7% | 61.9% |
| 9 | 0.031 | 100.0% | 1.329 | 62.5% | 62.1% | 62.5% | 61.7% |
| 10 | 0.015 | 100.0% | 1.441 | 60.0% | 59.7% | 60.0% | 59.4% |

### 4.3 Overall Comparison

| Metric | MaxPool | AvgPool |
|---|---:|---:|
| Best Validation Accuracy | 62.5% (Epoch 10) | 63.7% (Epoch 7) |
| Best Macro Precision | 67.0% (Epoch 5) | 70.7% (Epoch 4) |
| Best Macro Recall | 62.5% (Epoch 10) | 63.7% (Epoch 7) |
| Best Macro F1 | 62.8% (Epoch 10) | 61.9% (Epoch 7) |
| Lowest Validation Loss | 1.118 (Epoch 6) | 1.077 (Epoch 6) |

### 4.4 Comparison and Discussion

The results show that the overall performance of MaxPool and AvgPool is relatively similar.

- AvgPool achieved slightly higher validation accuracy (63.7% vs. 62.5%) and a lower validation loss (1.077 vs. 1.118).
- AvgPool achieved a higher maximum macro precision (70.7%), but this result occurred at Epoch 4 and was not maintained in later epochs.
- MaxPool achieved a higher best macro F1-score (62.8% vs. 61.9%).

Both models showed signs of overfitting, as training accuracy continued to increase while validation performance fluctuated or decreased.

**Conclusion:** Neither pooling method showed a clear overall advantage. MaxPool performed slightly better in terms of its best macro F1-score, while AvgPool achieved slightly better validation accuracy and loss. Therefore, the difference between the two methods was limited, and no decisive winner can be identified.




Both experiments use AdamW as the optimizer. The weight_decay=0 setting serves as the control experiment, while weight_decay=1e-4 is used to evaluate the effect of Weight Decay. Using the same optimizer ensures that only the Weight Decay value changes, making the comparison fair.



## 5. Weight Decay Comparison: 0 vs. 1e-4

Both experiments used AdamW with identical model architecture, seed, data split, and training settings. The `weight_decay=0` experiment was used as the control to isolate the effect of Weight Decay.

### Results

| Epoch | Train Loss (WD=0) | Train Loss (WD=1e-4) | Val Loss (WD=0) | Val Loss (WD=1e-4) | Val Acc (Both) | Macro F1 (Both) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4.076 | 4.076 | 2.120 | 2.120 | 11.2% | 2.7% |
| 2 | 1.758 | 1.758 | 1.757 | 1.757 | 35.0% | 31.9% |
| 3 | 1.269 | 1.269 | 1.443 | 1.443 | 46.2% | 43.9% |
| 4 | 0.817 | 0.817 | 1.379 | 1.378 | 55.0% | 51.1% |
| 5 | 0.447 | 0.447 | 1.190 | 1.190 | 58.8% | 59.0% |
| 6 | 0.211 | 0.210 | 1.118 | 1.118 | 61.3% | 60.4% |
| 7 | 0.081 | 0.080 | 1.192 | 1.192 | 60.0% | 61.0% |
| 8 | 0.036 | 0.036 | 1.190 | 1.189 | 60.0% | 59.1% |
| 9 | 0.016 | 0.016 | 1.269 | 1.269 | 60.0% | 59.5% |
| 10 | 0.009 | 0.009 | 1.286 | 1.286 | 62.5% | 62.8% |

### Conclusion

The two experiments produced nearly identical results. Weight Decay with `1e-4` did not lead to a noticeable improvement in validation performance compared with `weight_decay=0`.

The best validation accuracy and macro F1 remained 62.5% and 62.8%, respectively. Therefore, this Weight Decay value had a negligible effect on the model's performance in this experiment.



## 6. Learning Rate Comparison: Fixed LR vs. ReduceLROnPlateau

The baseline model with a fixed learning rate was compared with a model using `ReduceLROnPlateau`. Both experiments used the same Adam optimizer, initial learning rate (0.001), model architecture, seed, data split, and training settings.

### Results

| Epoch | Fixed Val Loss | Scheduler Val Loss | Fixed Val Acc | Scheduler Val Acc | Scheduler LR |
|---:|---:|---:|---:|---:|---:|
| 1 | 2.120 | 2.120 | 11.2% | 11.2% | 0.001 |
| 2 | 1.757 | 1.757 | 35.0% | 35.0% | 0.001 |
| 3 | 1.443 | 1.443 | 46.2% | 46.2% | 0.001 |
| 4 | 1.379 | 1.379 | 55.0% | 55.0% | 0.001 |
| 5 | 1.190 | 1.190 | 58.8% | 58.8% | 0.001 |
| 6 | 1.118 | 1.118 | 61.3% | 61.3% | 0.001 |
| 7 | 1.192 | 1.192 | 60.0% | 60.0% | 0.001 |
| 8 | 1.190 | 1.190 | 60.0% | 60.0% | 0.001 |
| 9 | 1.269 | 1.269 | 60.0% | 60.0% | 0.001 |
| 10 | 1.286 | 1.268 | 62.5% | 63.7% | 0.0005 |

### Best Results

| Metric | Fixed LR | Scheduler |
|---|---:|---:|
| Best Validation Accuracy | 62.5% | 63.7% |
| Best Macro Precision | 67.0% | 67.0% |
| Best Macro Recall | 62.5% | 63.7% |
| Best Macro F1 | 62.8% | 64.1% |
| Lowest Validation Loss | 1.118 | 1.118 |

### Discussion and Conclusion

The two models produced identical results during the first nine epochs. After validation loss stopped improving, ReduceLROnPlateau reduced the learning rate from 0.001 to 0.0005.

In Epoch 10, the scheduler model achieved slightly better validation accuracy (63.7% vs. 62.5%) and macro F1 (64.1% vs. 62.8%).

**Conclusion:** The learning rate scheduler provided a small improvement in the final epoch, suggesting that reducing the learning rate helped the model achieve slightly better validation performance.








## Standard Batches vs Balanced Batches

### 1. Simulating Class Imbalance

To investigate the effect of batch composition on model training, a simulated imbalanced training dataset was created using the cleaned training split.

First, the original training dataset was divided into training and validation sets using a stratified 80/20 split with a fixed random seed (`SEED = 42`). This resulted in:

- Training set: 320 images
- Validation set: 80 images

Only the training split was used to create the simulated imbalance. The validation and test sets remained unchanged.

A fixed number of samples was randomly selected from each training class:

| Class | Original samples | Selected samples |
|---|---:|---:|
| ambulance | 40 | 40 |
| autobus | 40 | 35 |
| kamyun | 40 | 30 |
| kamyunet | 40 | 25 |
| minibus | 40 | 20 |
| savari | 40 | 15 |
| taxi | 40 | 10 |
| vanet | 40 | 5 |
| **Total** | **320** | **180** |

The selection was performed using `random.sample()` with a fixed seed to ensure reproducibility.

**Note:** The assignment requires simulating class imbalance using a fixed seed but does not prescribe exact sample counts. The distribution above was selected as the experimental design for this comparison.

### 2. Standard Batches

The first experiment uses the simulated imbalanced training dataset with a standard PyTorch DataLoader.

Configuration:

- Batch size: 32
- Shuffle: True
- Sampling method: Standard random shuffling
- Number of training images: 180

With standard shuffling, images are randomly ordered before each epoch. However, the number of examples from each class within a batch is not guaranteed to be equal.

### 3. Comparison with Balanced Batches

The second experiment will use a `BalancedBatchSampler` on the same simulated imbalanced training dataset.

For a batch size of 32 and 8 classes, each batch will contain exactly 4 examples from each class.

Both experiments will use the same:

- Simulated imbalanced training dataset
- Validation set
- Model architecture
- Optimizer and learning rate
- Training budget (number of epochs)

The purpose is to investigate whether balanced batch composition improves classification performance compared with standard random shuffling.

Validation performance will be used to compare the two approaches, while the test set will remain untouched for final evaluation.




## Training Budget and Sampling Comparison

Both experiments use the same simulated imbalanced training dataset containing 180 images.

### Standard Batches
- Batch size: 32
- Number of batches per epoch: 6
- The first 5 batches contain 32 images each.
- The last batch contains 20 images.
- Total image presentations per epoch: 180.

### Balanced Batches
- Batch size: 32
- Number of batches per epoch: 6
- Each batch contains 4 images from each of the 8 classes.
- Sampling with replacement is allowed, as specified in the project.
- Total image presentations per epoch: 192.

### Training Budget and Fairness

Both experiments use:
- The same number of epochs (10).
- The same number of batches per epoch (6).
- The same number of optimizer steps per epoch.
- The same model architecture, optimizer, learning rate, and validation set.

The number of image presentations is not identical: Standard Batches process 180 images per epoch, while Balanced Batches process 192 samples. This difference is a consequence of maintaining full, class-balanced batches.

The comparison therefore keeps the number of optimizer updates equal while acknowledging the difference in the number of processed samples.

Validation and test sets remain unchanged. Model performance is compared using validation accuracy, macro-F1, and per-class recall.










## BalancedBatchSampler Implementation

We implemented a custom `BalancedBatchSampler` by inheriting from PyTorch's `Sampler` class.

The goal is to create balanced batches from the same simulated imbalanced training dataset containing 180 images.

Since there are 8 classes and the batch size is 32, the sampler selects 4 images from each class in every batch.

### Implementation

```python
class BalancedBatchSampler(Sampler):

    def __init__(self, selected_indices, samples_per_class, num_batches):
        self.selected_indices = selected_indices
        self.samples_per_class = samples_per_class
        self.num_batches = num_batches

    def __iter__(self):
        for _ in range(self.num_batches):
            batch_indices = []

            for indices in self.selected_indices.values():
                each_class = random.sample(indices, k=self.samples_per_class)
                batch_indices.extend(each_class)

            random.shuffle(batch_indices)
            yield batch_indices

    def __len__(self):
        return self.num_batches
```

### How It Works

- `__init__` stores the selected image indices, the number of images per class, and the number of batches.
- `__iter__` creates each batch by randomly selecting 4 images from every class.
- `extend()` adds the selected indices to the batch.
- `random.shuffle()` mixes the order of images.
- `yield` delivers batches one at a time.
- `__len__` returns the total number of batches.

We use `train_dataset` in the DataLoader because our sampler generates original dataset indices, not Subset indices. Only the 180 selected images are used because the sampler selects indices from `selected_indices`.

### DataLoader

```python
balanced_batch_sampler = BalancedBatchSampler(
    selected_indices=selected_indices,
    samples_per_class=4,
    num_batches=len(imbalanced_train_loader)
)

balanced_train_loader = DataLoader(
    train_dataset,
    batch_sampler=balanced_batch_sampler
)
```

We do not pass `batch_size` or `shuffle` separately because we use `batch_sampler`.







### Analysis

Balanced Batches showed a slight improvement over Standard Batches in validation performance, especially in macro-F1 and precision.

However, the improvement was limited. One possible reason is the small number of available images in some classes. For example, the Vanet class contains only 5 training images in the simulated imbalanced dataset. As a result, the same images may be sampled repeatedly across different batches.

Repeated exposure to a small number of images may cause the model to memorize specific visual patterns instead of learning more general features. This can contribute to overfitting.

Data augmentation could potentially help address this limitation by introducing visual variations of the available images. However, it does not create new independent training examples.

### Best Results

| Metric | Standard Batches | Balanced Batches |
|---|---:|---:|
| Best Validation Accuracy | 47.5% | 48.8% |
| Best Macro-F1 | 44.7% | 45.3% |
| Best Precision | 46.4% | 55.5% |
| Best Recall | 47.5% | 48.8% |
| Lowest Validation Loss | 1.741 | 1.643 |

### Comparison

| Metric | Improvement with Balanced Batches |
|---|---:|
| Validation Accuracy | +1.3 percentage points |
| Macro-F1 | +0.6 percentage points |
| Precision | +9.1 percentage points |
| Recall | +1.3 percentage points |
| Validation Loss | -0.098 |

Overall, Balanced Batches achieved slightly better validation results, but the improvement was not substantial. The results suggest that balanced sampling helps reduce the effect of class imbalance, while the limited diversity of training images remains a possible challenge.

