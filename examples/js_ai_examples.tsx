// JavaScript/TypeScript AI/ML Examples

import React, { useState, useEffect, useCallback } from 'react';
import axios from 'axios';
import * as tf from '@tensorflow/tfjs';

// Neural Network Component
interface NeuralNetworkProps {
    inputSize: number;
    hiddenSize: number;
    numClasses: number;
}

const NeuralNetworkComponent: React.FC<NeuralNetworkProps> = ({
    inputSize,
    hiddenSize,
    numClasses
}) => {
    const [model, setModel] = useState<tf.LayersModel | null>(null);
    const [isTraining, setIsTraining] = useState(false);
    const [trainingProgress, setTrainingProgress] = useState(0);
    
    // Create model
    const createModel = useCallback(() => {
        const newModel = tf.sequential();
        
        newModel.add(tf.layers.dense({
            units: hiddenSize,
            activation: 'relu',
            inputShape: [inputSize]
        }));
        
        newModel.add(tf.layers.batchNormalization());
        newModel.add(tf.layers.dropout({ rate: 0.5 }));
        
        newModel.add(tf.layers.dense({
            units: hiddenSize,
            activation: 'relu'
        }));
        
        newModel.add(tf.layers.batchNormalization());
        newModel.add(tf.layers.dropout({ rate: 0.5 }));
        
        newModel.add(tf.layers.dense({
            units: numClasses,
            activation: 'softmax'
        }));
        
        newModel.compile({
            optimizer: 'adam',
            loss: 'categoricalCrossentropy',
            metrics: ['accuracy']
        });
        
        setModel(newModel);
    }, [inputSize, hiddenSize, numClasses]);
    
    // Train model
    const trainModel = useCallback(async (trainingData: tf.Tensor, labels: tf.Tensor) => {
        if (!model) return;
        
        setIsTraining(true);
        
        const history = await model.fit(trainingData, labels, {
            epochs: 10,
            batchSize: 32,
            validationSplit: 0.2,
            callbacks: {
                onEpochEnd: (epoch, logs) => {
                    setTrainingProgress((epoch + 1) / 10 * 100);
                    console.log(`Epoch ${epoch + 1}, Loss: ${logs?.loss}, Accuracy: ${logs?.acc}`);
                }
            }
        });
        
        setIsTraining(false);
        return history;
    }, [model]);
    
    // Make predictions
    const predict = useCallback(async (inputData: tf.Tensor) => {
        if (!model) return null;
        
        const predictions = model.predict(inputData) as tf.Tensor;
        return predictions.arraySync();
    }, [model]);
    
    useEffect(() => {
        createModel();
    }, [createModel]);
    
    return (
        <div>
            <h3>Neural Network Training</h3>
            <p>Input Size: {inputSize}, Hidden Size: {hiddenSize}, Classes: {numClasses}</p>
            
            {isTraining && (
                <div>
                    <p>Training Progress: {trainingProgress.toFixed(1)}%</p>
                    <div style={{ width: '100%', backgroundColor: '#e0e0e0' }}>
                        <div 
                            style={{ 
                                width: `${trainingProgress}%`, 
                                backgroundColor: '#4caf50',
                                height: '20px'
                            }}
                        />
                    </div>
                </div>
            )}
            
            <button onClick={() => trainModel(trainData, labels)} disabled={isTraining}>
                {isTraining ? 'Training...' : 'Train Model'}
            </button>
            
            <button onClick={() => predict(testData)} disabled={!model}>
                Make Predictions
            </button>
        </div>
    );
};

// Data processing utilities
class DataProcessor {
    static normalize(data: number[][]): number[][] {
        const mean = data.reduce((acc, row) => 
            row.map((val, i) => acc[i] + val), 
            new Array(data[0].length).fill(0)
        ).map(sum => sum / data.length);
        
        const std = data.reduce((acc, row) => 
            row.map((val, i) => acc[i] + Math.pow(val - mean[i], 2)), 
            new Array(data[0].length).fill(0)
        ).map(sum => Math.sqrt(sum / data.length));
        
        return data.map(row => 
            row.map((val, i) => (val - mean[i]) / std[i])
        );
    }
    
    static splitData(data: number[][], labels: number[], trainRatio: number = 0.8) {
        const splitIndex = Math.floor(data.length * trainRatio);
        
        return {
            trainData: data.slice(0, splitIndex),
            trainLabels: labels.slice(0, splitIndex),
            testData: data.slice(splitIndex),
            testLabels: labels.slice(splitIndex)
        };
    }
}

// API service for ML models
class MLAPIService {
    private baseURL: string;
    
    constructor(baseURL: string) {
        this.baseURL = baseURL;
    }
    
    async uploadDataset(file: File): Promise<{ datasetId: string }> {
        const formData = new FormData();
        formData.append('file', file);
        
        const response = await axios.post(`${this.baseURL}/upload`, formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
        });
        
        return response.data;
    }
    
    async trainModel(datasetId: string, config: any): Promise<{ modelId: string }> {
        const response = await axios.post(`${this.baseURL}/train`, {
            datasetId,
            config
        });
        
        return response.data;
    }
    
    async predict(modelId: string, data: number[]): Promise<{ prediction: number }> {
        const response = await axios.post(`${this.baseURL}/predict`, {
            modelId,
            data
        });
        
        return response.data;
    }
    
    async getModelMetrics(modelId: string): Promise<any> {
        const response = await axios.get(`${this.baseURL}/models/${modelId}/metrics`);
        return response.data;
    }
}

// Custom hook for ML operations
function useMLModel(modelId?: string) {
    const [model, setModel] = useState<any>(null);
    const [metrics, setMetrics] = useState<any>(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    
    const apiService = new MLAPIService('https://api.ml-service.com');
    
    const loadModel = useCallback(async () => {
        if (!modelId) return;
        
        setLoading(true);
        setError(null);
        
        try {
            const modelData = await apiService.getModelMetrics(modelId);
            setModel(modelData);
            setMetrics(modelData.metrics);
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Failed to load model');
        } finally {
            setLoading(false);
        }
    }, [modelId]);
    
    const makePrediction = useCallback(async (data: number[]) => {
        if (!modelId) return null;
        
        setLoading(true);
        setError(null);
        
        try {
            const result = await apiService.predict(modelId, data);
            return result.prediction;
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Prediction failed');
            return null;
        } finally {
            setLoading(false);
        }
    }, [modelId]);
    
    useEffect(() => {
        loadModel();
    }, [loadModel]);
    
    return {
        model,
        metrics,
        loading,
        error,
        makePrediction,
        refreshModel: loadModel
    };
}

// Export all components and utilities
export {
    NeuralNetworkComponent,
    DataProcessor,
    MLAPIService,
    useMLModel
};

export default NeuralNetworkComponent;
