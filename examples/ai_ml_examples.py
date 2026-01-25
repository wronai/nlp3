# AI/ML Test Examples

import torch
import torch.nn as nn
import torch.optim as optim
import tensorflow as tf
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import numpy as np

class NeuralNetwork(nn.Module):
    """Simple neural network for classification"""
    
    def __init__(self, input_size, hidden_size, num_classes):
        super(NeuralNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.bn1 = nn.BatchNorm1d(hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.bn2 = nn.BatchNorm1d(hidden_size)
        self.fc3 = nn.Linear(hidden_size, num_classes)
        self.dropout = nn.Dropout(0.5)
        
    def forward(self, x):
        x = torch.relu(self.bn1(self.fc1(x)))
        x = self.dropout(x)
        x = torch.relu(self.bn2(self.fc2(x)))
        x = self.dropout(x)
        x = self.fc3(x)
        return x

def train_model(model, train_loader, criterion, optimizer, epochs=10):
    """Train the neural network model"""
    model.train()
    for epoch in range(epochs):
        for batch_idx, (data, target) in enumerate(train_loader):
            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()
            
            if batch_idx % 100 == 0:
                print(f'Epoch {epoch}, Batch {batch_idx}, Loss: {loss.item():.4f}')

def predict(model, test_loader):
    """Make predictions using the trained model"""
    model.eval()
    predictions = []
    with torch.no_grad():
        for data, _ in test_loader:
            output = model(data)
            pred = output.argmax(dim=1)
            predictions.extend(pred.tolist())
    return predictions

# TensorFlow equivalent
class TensorFlowModel(tf.keras.Model):
    """TensorFlow implementation of the neural network"""
    
    def __init__(self, input_size, hidden_size, num_classes):
        super(TensorFlowModel, self).__init__()
        self.dense1 = tf.keras.layers.Dense(hidden_size, activation='relu')
        self.batch_norm1 = tf.keras.layers.BatchNormalization()
        self.dense2 = tf.keras.layers.Dense(hidden_size, activation='relu')
        self.batch_norm2 = tf.keras.layers.BatchNormalization()
        self.dense3 = tf.keras.layers.Dense(num_classes)
        self.dropout = tf.keras.layers.Dropout(0.5)
        
    def call(self, inputs, training=False):
        x = self.dense1(inputs)
        x = self.batch_norm1(x, training=training)
        x = self.dropout(x, training=training)
        x = self.dense2(x)
        x = self.batch_norm2(x, training=training)
        x = self.dropout(x, training=training)
        x = self.dense3(x)
        return x

def train_tensorflow_model(model, train_dataset, epochs=10):
    """Train TensorFlow model"""
    for epoch in range(epochs):
        for batch_x, batch_y in train_dataset:
            with tf.GradientTape() as tape:
                predictions = model(batch_x, training=True)
                loss = tf.keras.losses.sparse_categorical_crossentropy(batch_y, predictions)
                loss = tf.reduce_mean(loss)
            
            gradients = tape.gradient(loss, model.trainable_variables)
            optimizer.apply_gradients(zip(gradients, model.trainable_variables))
        
        print(f'Epoch {epoch}, Loss: {loss.numpy():.4f}')

# Scikit-learn model
def create_sklearn_model():
    """Create and train sklearn model"""
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    return model

def evaluate_model(model, X_test, y_test):
    """Evaluate model performance"""
    predictions = model.predict(X_test)
    accuracy = np.mean(predictions == y_test)
    return accuracy

# Data preprocessing
def preprocess_data(data):
    """Preprocess the input data"""
    # Normalize features
    mean = np.mean(data, axis=0)
    std = np.std(data, axis=0)
    normalized_data = (data - mean) / std
    
    return normalized_data, mean, std

# Model saving and loading
def save_pytorch_model(model, filepath):
    """Save PyTorch model"""
    torch.save(model.state_dict(), filepath)

def load_pytorch_model(model, filepath):
    """Load PyTorch model"""
    model.load_state_dict(torch.load(filepath))
    return model

# Hyperparameter tuning
def hyperparameter_tune(X_train, y_train):
    """Tune hyperparameters for best performance"""
    best_score = 0
    best_params = {}
    
    for n_estimators in [50, 100, 200]:
        for max_depth in [5, 10, 15]:
            model = RandomForestClassifier(
                n_estimators=n_estimators,
                max_depth=max_depth,
                random_state=42
            )
            
            scores = cross_val_score(model, X_train, y_train, cv=5)
            mean_score = scores.mean()
            
            if mean_score > best_score:
                best_score = mean_score
                best_params = {
                    'n_estimators': n_estimators,
                    'max_depth': max_depth
                }
    
    return best_params, best_score
