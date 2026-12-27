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