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