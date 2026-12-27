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





#  what does audit.py to do?
audit figure out image number of each class in train,test....


========================================
Split: train                                                            داده ها هر کلاس باهم برابر است پس کلاس ها balance هستند 
========================================               اما ممکنه داده هنوز نامتوزان باشه چون ما تصاویر خراب رو بررسی نکردیم 
ambulance : 50
autobus : 50                                            یا تصاویر تکراری  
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