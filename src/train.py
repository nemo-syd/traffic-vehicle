import torch
import torch.nn as nn
import torch.optim as optim

from model import SimpleCNN
from data_loader import  balanced_train_loader, val_loader, device
import copy
from sklearn.metrics import precision_score, recall_score, f1_score




def run_epoch(model, loader, criterion, device, optimizer=None):
    
    is_training = optimizer is not None
    
    model.train(is_training)
    
    total_loss = 0.0
    total_correct = 0
    total_examples = 0
    
    all_predictions = []
    all_labels = []
    
    
    for images, labels in loader:
        images = images.to(device)
        labels = labels.to(device)
        
        if is_training:
            optimizer.zero_grad(set_to_none=True) # idtead of grad-->zero-->None    alofthem because pytorch +privious gradient
        
        with torch.set_grad_enabled(is_training):
            logits = model(images)
            loss = criterion(logits, labels)
            if is_training:
                loss.backward()
                optimizer.step()
        
        
        
        batch_size = labels.size(0)
        predictions = logits.argmax(dim=1)

        total_loss += loss.item() * batch_size
        total_correct += (predictions == labels).sum().item()
        total_examples += batch_size
        
        all_predictions.extend(predictions.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())
    
    average_loss = total_loss / total_examples
    accuracy = total_correct / total_examples
    
    macro_precision = precision_score(
        all_labels, all_predictions,
        average="macro", zero_division=0
    )

    macro_recall = recall_score(
        all_labels, all_predictions,
        average="macro", zero_division=0
    )

    macro_f1 = f1_score(
        all_labels, all_predictions,
        average="macro", zero_division=0
    )
    
    
    return average_loss, accuracy, macro_precision, macro_recall, macro_f1    

# Create the model
model = SimpleCNN().to(device)                 #model = SimpleCNN().to(device)
                                                   # model.load_state_dict(
                                                        # torch.load("best_model.pth", map_location=device)
                                                    # if we want to use weight prettain but no we don't wan it because we would compare aug with no aug farely 

# Define loss function
criterion = nn.CrossEntropyLoss()

# Define optimizer
optimizer = optim.Adam(model.parameters(), lr=0.001) #This parameter helps prevent the model weights from becoming too large. for adamw




# Number of epochs
EPOCHS = 10



history = {
    "train_loss": [],
    "val_loss": [],
    "train_accuracy": [],
    "val_accuracy": [],
    "val_precision": [],
    "val_recall": [],
    "val_f1": []
    }

best_val_accuracy = -1.0    # why do we start at -1? because accuracy always between 0 and 1 so first result obvisoly better than -1

best_model_state = copy.deepcopy(model.state_dict())  # copy from present situation of weight


for epoch in range(EPOCHS):

    train_loss, train_accuracy, train_precision, train_recall, train_f1 = run_epoch(
        model,
        balanced_train_loader,
        criterion,
        device,
        optimizer
    )
    val_loss, val_accuracy, val_precision, val_recall, val_f1 = run_epoch(
        model,
        val_loader,
        criterion,
        device
        )

    
    
    
    history["train_loss"].append(train_loss)
    history["val_loss"].append(val_loss)
    history["val_precision"].append(val_precision)
    history["val_recall"].append(val_recall)
    history["val_f1"].append(val_f1)
    history["train_accuracy"].append(train_accuracy)
    history["val_accuracy"].append(val_accuracy)
    if val_accuracy > best_val_accuracy:

        best_val_accuracy = val_accuracy     

        best_model_state = copy.deepcopy(model.state_dict())

    print(
        f"Epoch {epoch + 1:02d}/{EPOCHS} | "
        f"Train Loss: {train_loss:.3f} | "
        f"Train Accuracy: {train_accuracy:.1%} | "
        f"Val Loss: {val_loss:.3f} | "
        f"Val Accuracy: {val_accuracy:.1%} | "
        f"Val F1: {val_f1:.1%} | "
        f"Val Precision: {val_precision:.1%} | "
        f"Val Recall: {val_recall:.1%} | "
       
    )


model.load_state_dict(best_model_state) #At the end of the training, this line loads the best saved weights back into the model.


torch.save(best_model_state, "best_checkpoint_balancebatch.pth")  #Save the best checkpoint by a validation metric.