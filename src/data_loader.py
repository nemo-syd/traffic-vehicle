import numpy as np 
import random

import torch
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
from torch.utils.data import DataLoader, Subset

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

transform_train = transforms.Compose([
    transforms.Resize((256,256)),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomRotation(degrees=10),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=(0.5, 0.5, 0.5),
        std=(0.5, 0.5,0.5)
)

])



# When we load a dataset using `ImageFolder`, the images 
# are arranged within it in a specific order, and each image is assigned a number or index.
train_dataset = datasets.ImageFolder(
    DATA_ROOT/"train",
    transform = transform_train
)
valid_dataset = datasets.ImageFolder(
    DATA_ROOT/"train",
    transform = transform
)

test_dataset = datasets.ImageFolder(
    DATA_ROOT/"test",
    transform = transform
)


assert train_dataset.class_to_idx == test_dataset.class_to_idx
assert valid_dataset.class_to_idx == test_dataset.class_to_idx
assert train_dataset.samples == valid_dataset.samples



# Split Train into Train and Validation

indices = np.arange(len(train_dataset))     #[0, 1, 2, 3, 4, 5, ..., 399]
labels = train_dataset.targets   # number of class -->  ( vanet 0   ambulance 1) for example

train_indices, val_indices = train_test_split(
    indices,
    test_size=0.2,
    random_state=SEED,
    stratify=labels    #This means that, in addition to being random, it attempts to preserve the class proportions in the training and validation sets.
)


# Create Train and Validation datasets

train_subset = Subset(train_dataset, train_indices) # from train_dataset return indoces and put in trainsubset
val_subset = Subset(valid_dataset, val_indices)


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
