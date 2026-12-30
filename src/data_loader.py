import numpy as np 
import random

import torch
import torch.optim as optim
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms

from pathlib import Path
from sklearn.model_selection import train_test_split


SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)
    
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
DATA_ROOT = Path(r"E:\Project-02\dataset_cleaned")
print(f"Using device: {device}")


transform = transforms.Compose([
    transforms.Resize((256,256)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=(0.5, 0.5, 0.5),
        std=(0.5, 0.5,0.5)
)

])

# transform_train = transforms.Compose([
#     transforms.Resize((256,256)),
#     transforms.RandomHorizontalFlip(p=0.5),
#     transforms.RandomRotation(degrees=10),
#     transforms.ToTensor(),
#     transforms.Normalize(
#         mean=(0.5, 0.5, 0.5),
#         std=(0.5, 0.5,0.5)
# )

# ])



# When we load a dataset using `ImageFolder`, the images 
# are arranged within it in a specific order, and each image is assigned a number or index.
train_dataset = datasets.ImageFolder(
    DATA_ROOT/"train",
    transform = transform
)


test_dataset = datasets.ImageFolder(
    DATA_ROOT/"test",
    transform = transform
)


assert train_dataset.class_to_idx == test_dataset.class_to_idx
# assert valid_dataset.class_to_idx == test_dataset.class_to_idx
# assert train_dataset.samples == valid_dataset.samples



# Split Train into Train and Validation

indices = np.arange(len(train_dataset))     #[0, 1, 2, 3, 4, 5, ..., 399]
labels = train_dataset.targets   # number of class -->  ( vanet 0   ambulance 1) for example

train_indices, val_indices = train_test_split(
    indices,
    test_size=0.2,
    random_state=SEED,
    stratify=labels    #This means that, in addition to being random, it attempts to preserve the class proportions in the training and validation sets.
)

train_labels = []

for index in train_indices:
    label = train_dataset.targets[index]
    train_labels.append(label)            #Here, we determine the class label of the image based on its index.



class_indices = {}     #We create an empty dictionary to store the indices of the images for each class separately.
for name, idx in train_dataset.class_to_idx.items():
    indix = []
    for i,andis in enumerate(train_indices):
        if train_labels[i]==idx:
            indix.append(andis)

    class_indices[name] = indix


for name, indices in class_indices.items():
    print(name, len(indices))

sample_per_class = {}

k = [40, 35, 30, 25, 20, 15, 10, 5]

for name, number in zip(train_dataset.classes, k):
    sample_per_class[name] = number





selected_indices = {}

for name, indices in class_indices.items():
    number = sample_per_class[name]
    selected = random.sample(indices, number)
    selected_indices[name] = selected

imbalanced_indices = []

for indices in selected_indices.values():
    imbalanced_indices.extend(indices)

imbalanced_train_subset = Subset(train_dataset, imbalanced_indices)#Subset creates a new dataset of selected images, without deleting or modifying the images in the original dataset.
imbalanced_labels = []

for index in imbalanced_indices:
    label = train_dataset.targets[index]
    imbalanced_labels.append(label)         #This section is to ensure that the selections are correct.

for name, idx in train_dataset.class_to_idx.items():
    count = imbalanced_labels.count(idx)
    print(f"{name}: {count}")


imbalanced_train_loader = DataLoader(
    imbalanced_train_subset,
    batch_size=32,
    shuffle=True
)
# Create Train and Validation datasets

train_subset = Subset(train_dataset, train_indices) # from train_dataset return indoces and put in trainsubset
val_subset = Subset(train_dataset, val_indices)


# Load Unclean dataset separately

unclean_dataset = datasets.ImageFolder(
    root=DATA_ROOT / "unclean",
    transform=transform
)


# Create DataLoaders

BATCH_SIZE = 32

train_loader = DataLoader(
    train_subset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

val_loader = DataLoader(
    val_subset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

unclean_loader = DataLoader(
    unclean_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


# Print dataset information

print("Train images:", len(train_subset))
print("Validation images:", len(val_subset))
print("Test images:", len(test_dataset))
print("Unclean images:", len(unclean_dataset))
print("Number of classes:", len(train_dataset.classes))



# Get one (batch)of training data
images, labels = next(iter(train_loader))

print("Images shape:", images.shape)
print("Labels shape:", labels.shape)

print("First 10 labels:", labels[:10])
print("Class mapping:", train_dataset.class_to_idx)

