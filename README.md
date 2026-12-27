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