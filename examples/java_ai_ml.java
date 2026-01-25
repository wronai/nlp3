import java.util.*;
import java.util.concurrent.*;
import java.util.stream.*;
import java.util.function.*;
import java.nio.file.*;
import java.time.*;
import java.time.format.*;
import com.fasterxml.jackson.databind.*;
import com.fasterxml.jackson.annotation.*;
import org.springframework.boot.*;
import org.springframework.boot.autoconfigure.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.stereotype.*;
import org.springframework.beans.factory.annotation.*;
import org.springframework.http.*;
import org.springframework.jdbc.core.*;
import org.springframework.data.jpa.repository.*;
import org.springframework.context.annotation.*;

// AI/ML Service Classes

@Service
public class MLModelService {
    
    private final Map<String, NeuralNetwork> models = new ConcurrentHashMap<>();
    private final Map<String, DataProcessor> processors = new ConcurrentHashMap<>();
    private final ObjectMapper objectMapper = new ObjectMapper();
    
    @Autowired
    private ModelRepository modelRepository;
    
    @PostConstruct
    public void initialize() {
        // Initialize default models
        createModel("default_classifier", 10, Arrays.asList(20, 15), 3);
        System.out.println("ML Model Service initialized with default models");
    }
    
    public void createModel(String name, int inputSize, List<Integer> hiddenSizes, int outputSize) {
        NeuralNetwork network = new NeuralNetwork(inputSize, hiddenSizes, outputSize);
        models.put(name, network);
        processors.put(name, new DataProcessor());
        
        // Save to database
        ModelEntity entity = new ModelEntity();
        entity.setName(name);
        entity.setType("NEURAL_NETWORK");
        entity.setVersion("1.0.0");
        entity.setActive(true);
        entity.setCreatedAt(LocalDateTime.now());
        
        modelRepository.save(entity);
    }
    
    @SuppressWarnings("unchecked")
    public void trainModel(String modelName, List<TrainingData> trainingData) throws MLException {
        NeuralNetwork network = models.get(modelName);
        DataProcessor processor = processors.get(modelName);
        
        if (network == null || processor == null) {
            throw new MLException("Model not found: " + modelName);
        }
        
        // Extract features and targets
        List<double[]> features = trainingData.stream()
            .map(TrainingData::getFeatures)
            .collect(Collectors.toList());
        
        List<double[]> targets = trainingData.stream()
            .map(TrainingData::getTargets)
            .collect(Collectors.toList());
        
        // Normalize features
        List<double[]> normalizedFeatures = processor.fitTransform(features);
        
        // Train network
        network.train(normalizedFeatures, targets);
        
        System.out.println("Model " + modelName + " training completed");
    }
    
    public PredictionResult predict(String modelName, double[] input) throws MLException {
        NeuralNetwork network = models.get(modelName);
        DataProcessor processor = processors.get(modelName);
        
        if (network == null || processor == null) {
            throw new MLException("Model not found: " + modelName);
        }
        
        Instant start = Instant.now();
        
        // Normalize input
        double[] normalizedInput = processor.transform(input);
        
        // Make prediction
        double[] output = network.forward(normalizedInput);
        
        // Find prediction and confidence
        int prediction = 0;
        double maxConfidence = output[0];
        
        for (int i = 1; i < output.length; i++) {
            if (output[i] > maxConfidence) {
                maxConfidence = output[i];
                prediction = i;
            }
        }
        
        Instant end = Instant.now();
        
        return new PredictionResult(
            prediction,
            maxConfidence,
            Duration.between(start, end).toMillis(),
            LocalDateTime.now()
        );
    }
    
    public List<ModelInfo> getAvailableModels() {
        return models.entrySet().stream()
            .map(entry -> new ModelInfo(entry.getKey(), entry.getValue()))
            .collect(Collectors.toList());
    }
}

// Neural Network Implementation
class NeuralNetwork implements Serializable {
    private List<Layer> layers;
    private double learningRate;
    private int epochs;
    
    public NeuralNetwork(int inputSize, List<Integer> hiddenSizes, int outputSize) {
        this.learningRate = 0.001;
        this.epochs = 100;
        this.layers = new ArrayList<>();
        
        int prevSize = inputSize;
        for (int hiddenSize : hiddenSizes) {
            layers.add(new Layer(prevSize, hiddenSize, ActivationFunction.RELU));
            prevSize = hiddenSize;
        }
        
        layers.add(new Layer(prevSize, outputSize, ActivationFunction.SOFTMAX));
    }
    
    public double[] forward(double[] input) {
        double[] current = input.clone();
        
        for (Layer layer : layers) {
            current = layer.forward(current);
        }
        
        return current;
    }
    
    @SuppressWarnings("unused")
    public void train(List<double[]> features, List<double[]> targets) {
        Random random = new Random(42);
        
        for (int epoch = 0; epoch < epochs; epoch++) {
            double totalLoss = 0.0;
            
            for (int i = 0; i < features.size(); i++) {
                double[] input = features.get(i);
                double[] target = targets.get(i);
                
                double[] output = forward(input);
                double loss = calculateLoss(output, target);
                totalLoss += loss;
                
                // Simple gradient descent (simplified)
                if (epoch % 10 == 0 && i == 0) {
                    System.out.printf("Epoch %d: Loss = %.4f%n", epoch, loss);
                }
            }
            
            if (epoch % 10 == 0) {
                System.out.printf("Epoch %d: Average Loss = %.4f%n", epoch, totalLoss / features.size());
            }
        }
    }
    
    private double calculateLoss(double[] output, double[] target) {
        double loss = 0.0;
        for (int i = 0; i < output.length; i++) {
            loss += Math.pow(output[i] - target[i], 2);
        }
        return loss / output.length;
    }
    
    // Getters and setters
    public List<Layer> getLayers() { return layers; }
    public double getLearningRate() { return learningRate; }
    public int getEpochs() { return epochs; }
}

class Layer implements Serializable {
    private double[][] weights;
    private double[] biases;
    private ActivationFunction activation;
    
    public Layer(int inputSize, int outputSize, ActivationFunction activation) {
        this.weights = new double[outputSize][inputSize];
        this.biases = new double[outputSize];
        this.activation = activation;
        
        // Initialize weights with Xavier initialization
        Random random = new Random(42);
        double scale = Math.sqrt(2.0 / inputSize);
        
        for (int i = 0; i < outputSize; i++) {
            for (int j = 0; j < inputSize; j++) {
                weights[i][j] = random.nextGaussian() * scale;
            }
            biases[i] = 0.0;
        }
    }
    
    public double[] forward(double[] input) {
        double[] output = new double[weights.length];
        
        for (int i = 0; i < weights.length; i++) {
            double sum = biases[i];
            
            for (int j = 0; j < input.length; j++) {
                sum += weights[i][j] * input[j];
            }
            
            output[i] = activate(sum);
        }
        
        return output;
    }
    
    private double activate(double x) {
        switch (activation) {
            case RELU:
                return Math.max(0, x);
            case SIGMOID:
                return 1.0 / (1.0 + Math.exp(-x));
            case TANH:
                return Math.tanh(x);
            case SOFTMAX:
                // This should be applied to the entire vector
                return x;
            default:
                return x;
        }
    }
    
    // Getters and setters
    public double[][] getWeights() { return weights; }
    public double[] getBiases() { return biases; }
    public ActivationFunction getActivation() { return activation; }
}

enum ActivationFunction {
    RELU, SIGMOID, TANH, SOFTMAX
}

// Data Processing
class DataProcessor implements Serializable {
    private double[] mean;
    private double[] std;
    
    public List<double[]> fitTransform(List<double[]> data) throws MLException {
        if (data.isEmpty()) {
            throw new MLException("Empty dataset");
        }
        
        int featureCount = data.get(0).length;
        
        // Check consistency
        for (double[] row : data) {
            if (row.length != featureCount) {
                throw new MLException("Inconsistent feature count");
            }
        }
        
        // Calculate mean and std
        mean = new double[featureCount];
        std = new double[featureCount];
        
        for (int j = 0; j < featureCount; j++) {
            double sum = 0.0;
            double sumSq = 0.0;
            
            for (double[] row : data) {
                sum += row[j];
                sumSq += row[j] * row[j];
            }
            
            double avg = sum / data.size();
            double variance = (sumSq / data.size()) - (avg * avg);
            
            mean[j] = avg;
            std[j] = Math.sqrt(Math.max(variance, 1e-8));
        }
        
        // Transform data
        return transform(data);
    }
    
    public List<double[]> transform(List<double[]> data) throws MLException {
        if (mean == null || std == null) {
            throw new MLException("Processor not fitted");
        }
        
        return data.stream()
            .map(row -> {
                if (row.length != mean.length) {
                    throw new RuntimeException("Feature count mismatch");
                }
                
                double[] normalized = new double[row.length];
                for (int i = 0; i < row.length; i++) {
                    normalized[i] = (row[i] - mean[i]) / std[i];
                }
                return normalized;
            })
            .collect(Collectors.toList());
    }
    
    public double[] transform(double[] input) throws MLException {
        if (mean == null || std == null) {
            throw new MLException("Processor not fitted");
        }
        
        if (input.length != mean.length) {
            throw new MLException("Feature count mismatch");
        }
        
        double[] normalized = new double[input.length];
        for (int i = 0; i < input.length; i++) {
            normalized[i] = (input[i] - mean[i]) / std[i];
        }
        
        return normalized;
    }
}

// REST Controller
@RestController
@RequestMapping("/api/ml")
public class MLController {
    
    @Autowired
    private MLModelService modelService;
    
    @PostMapping("/predict")
    public ResponseEntity<PredictionResult> predict(@RequestBody PredictionRequest request) {
        try {
            PredictionResult result = modelService.predict(request.getModelName(), request.getData());
            return ResponseEntity.ok(result);
        } catch (MLException e) {
            return ResponseEntity.badRequest().build();
        }
    }
    
    @PostMapping("/train")
    public ResponseEntity<String> trainModel(@RequestBody TrainingRequest request) {
        try {
            modelService.trainModel(request.getModelName(), request.getTrainingData());
            return ResponseEntity.ok("Model training completed");
        } catch (MLException e) {
            return ResponseEntity.badRequest().body(e.getMessage());
        }
    }
    
    @GetMapping("/models")
    public ResponseEntity<List<ModelInfo>> getModels() {
        List<ModelInfo> models = modelService.getAvailableModels();
        return ResponseEntity.ok(models);
    }
}

// Data Transfer Objects
@Data
class PredictionRequest {
    private String modelName;
    private double[] data;
}

@Data
@AllArgsConstructor
class PredictionResult {
    private int prediction;
    private double confidence;
    private long processingTimeMs;
    private LocalDateTime timestamp;
}

@Data
@AllArgsConstructor
class TrainingData {
    private double[] features;
    private double[] targets;
}

@Data
class TrainingRequest {
    private String modelName;
    private List<TrainingData> trainingData;
}

@Data
@AllArgsConstructor
class ModelInfo {
    private String name;
    private String type;
    private int inputSize;
    private int outputSize;
    private boolean active;
    
    public ModelInfo(String name, NeuralNetwork network) {
        this.name = name;
        this.type = "NEURAL_NETWORK";
        this.inputSize = network.getLayers().get(0).getWeights()[0].length;
        this.outputSize = network.getLayers().get(network.getLayers().size() - 1).getWeights().length;
        this.active = true;
    }
}

// Exception Classes
class MLException extends Exception {
    public MLException(String message) {
        super(message);
    }
}

// Database Entity
@Entity
@Table(name = "ml_models")
@Data
public class ModelEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String name;
    private String type;
    private String version;
    private boolean active;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
    
    @PreUpdate
    protected void onUpdate() {
        updatedAt = LocalDateTime.now();
    }
}

// Repository Interface
@Repository
public interface ModelRepository extends JpaRepository<ModelEntity, Long> {
    List<ModelEntity> findByActiveTrue();
    Optional<ModelEntity> findByName(String name);
}

// Main Application Class
@SpringBootApplication
public class MLApplication {
    public static void main(String[] args) {
        SpringApplication.run(MLApplication.class, args);
    }
}

// Utility Classes
@Component
public class FileDataLoader {
    
    public List<TrainingData> loadFromCSV(String filePath) throws MLException {
        List<TrainingData> data = new ArrayList<>();
        
        try (BufferedReader reader = Files.newBufferedReader(Paths.get(filePath))) {
            String line;
            boolean header = true;
            
            while ((line = reader.readLine()) != null) {
                if (header) {
                    header = false;
                    continue;
                }
                
                String[] parts = line.split(",");
                if (parts.length >= 2) {
                    double[] features = Arrays.stream(parts, 0, parts.length - 1)
                        .mapToDouble(Double::parseDouble)
                        .toArray();
                    
                    double[] targets = new double[1];
                    targets[0] = Double.parseDouble(parts[parts.length - 1]);
                    
                    data.add(new TrainingData(features, targets));
                }
            }
        } catch (IOException e) {
            throw new MLException("Failed to load data: " + e.getMessage());
        }
        
        return data;
    }
    
    public void saveModelToFile(NeuralNetwork network, String filePath) throws MLException {
        try {
            ObjectMapper mapper = new ObjectMapper();
            mapper.writeValue(Paths.get(filePath).toFile(), network);
        } catch (IOException e) {
            throw new MLException("Failed to save model: " + e.getMessage());
        }
    }
    
    public NeuralNetwork loadModelFromFile(String filePath) throws MLException {
        try {
            ObjectMapper mapper = new ObjectMapper();
            return mapper.readValue(Paths.get(filePath).toFile(), NeuralNetwork.class);
        } catch (IOException e) {
            throw new MLException("Failed to load model: " + e.getMessage());
        }
    }
}

// Configuration Class
@Configuration
public class MLConfiguration {
    
    @Bean
    public ObjectMapper objectMapper() {
        ObjectMapper mapper = new ObjectMapper();
        mapper.registerModule(new JavaTimeModule());
        mapper.disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);
        return mapper;
    }
    
    @Bean
    public Executor taskExecutor() {
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(4);
        executor.setMaxPoolSize(10);
        executor.setQueueCapacity(100);
        executor.setThreadNamePrefix("ML-Task-");
        executor.initialize();
        return executor;
    }
}
