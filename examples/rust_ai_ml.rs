use std::collections::HashMap;
use std::error::Error;
use std::fs::File;
use std::io::{self, BufRead, BufReader};
use std::time::{Duration, Instant};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use tokio::net::TcpListener;
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use uuid::Uuid;

// Custom error types
#[derive(Debug)]
enum MLModelError {
    InvalidInput(String),
    ModelNotLoaded,
    PredictionFailed(String),
    SerializationError(String),
}

impl std::fmt::Display for MLModelError {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        match self {
            MLModelError::InvalidInput(msg) => write!(f, "Invalid input: {}", msg),
            MLModelError::ModelNotLoaded => write!(f, "Model not loaded"),
            MLModelError::PredictionFailed(msg) => write!(f, "Prediction failed: {}", msg),
            MLModelError::SerializationError(msg) => write!(f, "Serialization error: {}", msg),
        }
    }
}

impl Error for MLModelError {}

// Neural Network structure
#[derive(Debug, Clone, Serialize, Deserialize)]
struct NeuralNetwork {
    layers: Vec<Layer>,
    learning_rate: f64,
    epochs: u32,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct Layer {
    weights: Vec<Vec<f64>>,
    biases: Vec<f64>,
    activation: ActivationFunction,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
enum ActivationFunction {
    ReLU,
    Sigmoid,
    Tanh,
    Softmax,
}

impl NeuralNetwork {
    fn new(input_size: usize, hidden_sizes: &[usize], output_size: usize) -> Self {
        let mut layers = Vec::new();
        let mut prev_size = input_size;
        
        for &hidden_size in hidden_sizes {
            layers.push(Layer {
                weights: Self::initialize_weights(prev_size, hidden_size),
                biases: vec![0.0; hidden_size],
                activation: ActivationFunction::ReLU,
            });
            prev_size = hidden_size;
        }
        
        layers.push(Layer {
            weights: Self::initialize_weights(prev_size, output_size),
            biases: vec![0.0; output_size],
            activation: ActivationFunction::Softmax,
        });
        
        Self {
            layers,
            learning_rate: 0.001,
            epochs: 100,
        }
    }
    
    fn initialize_weights(input_size: usize, output_size: usize) -> Vec<Vec<f64>> {
        (0..output_size)
            .map(|_| {
                (0..input_size)
                    .map(|_| (rand::random::<f64>() - 0.5) * 2.0 / (input_size as f64).sqrt())
                    .collect()
            })
            .collect()
    }
    
    fn forward(&self, input: &[f64]) -> Result<Vec<f64>, MLModelError> {
        let mut current = input.to_vec();
        
        for layer in &self.layers {
            current = self.forward_layer(&current, layer)?;
        }
        
        Ok(current)
    }
    
    fn forward_layer(&self, input: &[f64], layer: &Layer) -> Result<Vec<f64>, MLModelError> {
        let mut output = Vec::new();
        
        for (i, weight_row) in layer.weights.iter().enumerate() {
            let mut sum = layer.biases[i];
            
            for (j, &weight) in weight_row.iter().enumerate() {
                if j < input.len() {
                    sum += weight * input[j];
                }
            }
            
            output.push(self.activate(sum, &layer.activation));
        }
        
        Ok(output)
    }
    
    fn activate(&self, x: f64, activation: &ActivationFunction) -> f64 {
        match activation {
            ActivationFunction::ReLU => x.max(0.0),
            ActivationFunction::Sigmoid => 1.0 / (1.0 + (-x).exp()),
            ActivationFunction::Tanh => x.tanh(),
            ActivationFunction::Softmax => {
                // This should be applied to the entire vector, not individual values
                x
            }
        }
    }
    
    fn train(&mut self, training_data: &[(Vec<f64>, Vec<f64>)]) -> Result<(), MLModelError> {
        for epoch in 0..self.epochs {
            let mut total_loss = 0.0;
            
            for (input, target) in training_data {
                let output = self.forward(input)?;
                let loss = self.calculate_loss(&output, target);
                total_loss += loss;
                
                // Backpropagation would go here
                // For simplicity, we're just calculating loss
            }
            
            if epoch % 10 == 0 {
                println!("Epoch {}: Average Loss: {:.4}", epoch, total_loss / training_data.len() as f64);
            }
        }
        
        Ok(())
    }
    
    fn calculate_loss(&self, output: &[f64], target: &[f64]) -> f64 {
        if output.len() != target.len() {
            return f64::INFINITY;
        }
        
        output.iter()
            .zip(target.iter())
            .map(|(o, t)| (o - t).powi(2))
            .sum::<f64>() / output.len() as f64
    }
    
    fn predict(&self, input: &[f64]) -> Result<usize, MLModelError> {
        let output = self.forward(input)?;
        let max_index = output
            .iter()
            .enumerate()
            .max_by(|a, b| a.1.partial_cmp(b.1).unwrap_or(std::cmp::Ordering::Equal))
            .map(|(i, _)| i)
            .unwrap_or(0);
        
        Ok(max_index)
    }
}

// Data processing utilities
struct DataProcessor {
    mean: Option<Vec<f64>>,
    std: Option<Vec<f64>>,
}

impl DataProcessor {
    fn new() -> Self {
        Self {
            mean: None,
            std: None,
        }
    }
    
    fn fit(&mut self, data: &[Vec<f64>]) -> Result<(), MLModelError> {
        if data.is_empty() {
            return Err(MLModelError::InvalidInput("Empty dataset".to_string()));
        }
        
        let feature_count = data[0].len();
        let mut sums = vec![0.0; feature_count];
        let mut sums_sq = vec![0.0; feature_count];
        
        for row in data {
            if row.len() != feature_count {
                return Err(MLModelError::InvalidInput("Inconsistent feature count".to_string()));
            }
            
            for (i, &val) in row.iter().enumerate() {
                sums[i] += val;
                sums_sq[i] += val * val;
            }
        }
        
        let n = data.len() as f64;
        self.mean = Some(sums.iter().map(|&sum| sum / n).collect());
        
        self.std = Some(sums_sq.iter().zip(self.mean.as_ref().unwrap())
            .map(|(&sum_sq, &mean)| {
                let variance = (sum_sq / n) - (mean * mean);
                variance.sqrt().max(1e-8)
            })
            .collect());
        
        Ok(())
    }
    
    fn transform(&self, data: &[Vec<f64>]) -> Result<Vec<Vec<f64>>, MLModelError> {
        let mean = self.mean.as_ref().ok_or(MLModelError::ModelNotLoaded)?;
        let std = self.std.as_ref().ok_or(MLModelError::ModelNotLoaded)?;
        
        data.iter()
            .map(|row| {
                if row.len() != mean.len() {
                    Err(MLModelError::InvalidInput("Feature count mismatch".to_string()))
                } else {
                    Ok(row.iter()
                        .zip(mean.iter().zip(std.iter()))
                        .map(|(&val, (&m, &s))| (val - m) / s)
                        .collect())
                }
            })
            .collect()
    }
    
    fn fit_transform(&mut self, data: &[Vec<f64>]) -> Result<Vec<Vec<f64>>, MLModelError> {
        self.fit(data)?;
        self.transform(data)
    }
}

// Model manager
struct ModelManager {
    models: HashMap<String, NeuralNetwork>,
    processors: HashMap<String, DataProcessor>,
}

impl ModelManager {
    fn new() -> Self {
        Self {
            models: HashMap::new(),
            processors: HashMap::new(),
        }
    }
    
    fn create_model(&mut self, name: String, input_size: usize, hidden_sizes: &[usize], output_size: usize) -> Result<(), MLModelError> {
        let network = NeuralNetwork::new(input_size, hidden_sizes, output_size);
        self.models.insert(name.clone(), network);
        self.processors.insert(name, DataProcessor::new());
        Ok(())
    }
    
    fn train_model(&mut self, name: &str, training_data: &[(Vec<f64>, Vec<f64>)]) -> Result<(), MLModelError> {
        let network = self.models.get_mut(name).ok_or(MLModelError::ModelNotLoaded)?;
        let processor = self.processors.get_mut(name).ok_or(MLModelError::ModelNotLoaded)?;
        
        // Extract features and targets
        let features: Vec<Vec<f64>> = training_data.iter().map(|(x, _)| x.clone()).collect();
        let targets: Vec<Vec<f64>> = training_data.iter().map(|(_, y)| y.clone()).collect();
        
        // Normalize features
        let normalized_features = processor.fit_transform(&features)?;
        
        // Combine normalized features with targets
        let normalized_data: Vec<(Vec<f64>, Vec<f64>)> = normalized_features
            .into_iter()
            .zip(targets.into_iter())
            .collect();
        
        network.train(&normalized_data)
    }
    
    fn predict(&self, name: &str, input: &[f64]) -> Result<usize, MLModelError> {
        let network = self.models.get(name).ok_or(MLModelError::ModelNotLoaded)?;
        let processor = self.processors.get(name).ok_or(MLModelError::ModelNotLoaded)?;
        
        let normalized_input = processor.transform(&[input.to_vec()])?;
        network.predict(&normalized_input[0])
    }
    
    fn save_model(&self, name: &str, filepath: &str) -> Result<(), MLModelError> {
        let network = self.models.get(name).ok_or(MLModelError::ModelNotLoaded)?;
        let json = serde_json::to_string(network)
            .map_err(|e| MLModelError::SerializationError(e.to_string()))?;
        
        std::fs::write(filepath, json)
            .map_err(|e| MLModelError::SerializationError(e.to_string()))?;
        
        Ok(())
    }
    
    fn load_model(&mut self, name: String, filepath: &str) -> Result<(), MLModelError> {
        let json = std::fs::read_to_string(filepath)
            .map_err(|e| MLModelError::SerializationError(e.to_string()))?;
        
        let network: NeuralNetwork = serde_json::from_str(&json)
            .map_err(|e| MLModelError::SerializationError(e.to_string()))?;
        
        self.models.insert(name, network);
        self.processors.insert(name, DataProcessor::new());
        Ok(())
    }
}

// HTTP API server
#[derive(Deserialize)]
struct PredictionRequest {
    model_name: String,
    data: Vec<f64>,
}

#[derive(Serialize)]
struct PredictionResponse {
    prediction: usize,
    confidence: f64,
    processing_time: Duration,
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let listener = TcpListener::bind("127.0.0.1:8080").await?;
    println!("Server listening on 127.0.0.1:8080");
    
    let mut model_manager = ModelManager::new();
    
    // Create a sample model
    model_manager.create_model("sample_model".to_string(), 10, &[20, 15], 3)?;
    
    loop {
        let (mut socket, addr) = listener.accept().await?;
        println!("New connection from: {}", addr);
        
        tokio::spawn(async move {
            let mut buffer = [0; 1024];
            
            loop {
                match socket.read(&mut buffer).await {
                    Ok(0) => break, // Connection closed
                    Ok(n) => {
                        let request = String::from_utf8_lossy(&buffer[..n]);
                        println!("Received: {}", request);
                        
                        // Simple echo response
                        let response = format!("Echo: {}", request);
                        if let Err(e) = socket.write_all(response.as_bytes()).await {
                            eprintln!("Failed to write to socket: {}", e);
                            break;
                        }
                    }
                    Err(e) => {
                        eprintln!("Failed to read from socket: {}", e);
                        break;
                    }
                }
            }
        });
    }
}

fn rand() -> Rand {
    Rand { state: 123456789 }
}

struct Rand {
    state: u64,
}

impl Rand {
    fn random(&mut self) -> f64 {
        self.state = self.state.wrapping_mul(1103515245).wrapping_add(12345);
        (self.state as f64) / (u64::MAX as f64)
    }
}
