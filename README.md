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


### Duplicate Image Detection

Duplicate images were detected using the SHA-256 hashing algorithm.

The pixel data of each image was extracted and hashed. Images with identical hash values were considered exact duplicates.

**Results:**
- Train: No exact duplicates detected.
- Test: No exact duplicates detected.
- Unclean: No exact duplicates detected.
- Cross-split duplicates: None detected.

**Conclusion:**

No exact duplicate images were found across the three dataset splits. Therefore, no images needed to be removed due to exact duplication.

Note: This method detects exact pixel-level duplicates and does not identify visually similar images with different resolutions, crops, or modifications.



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