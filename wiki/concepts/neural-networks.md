---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [algorithm, neural-networks, deep-learning, AI]
category: concept
---

# Neural Networks

## Overview
Neural networks are computing systems inspired by the biological neural networks in the human brain. They learn tasks by considering examples, generally without being programmed with task-specific rules, and form the foundation of deep learning. These networks consist of interconnected layers of nodes (neurons) that process information using connectionist approaches.

## Key Points
- Inspired by biological neural networks in the brain
- Consist of interconnected layers: input, hidden, and output layers
- Learn by adjusting connection weights based on training data
- Foundation of deep learning when networks have many layers
- Excel at pattern recognition in complex data (images, text, speech)

## Details

### Biological Inspiration

Neural networks draw inspiration from biological neurons:
- **Biological neuron**: Receives signals through dendrites, processes them, and sends output through axon
- **Artificial neuron**: Receives inputs, applies weights, sums them, applies activation function, produces output
- **Synapses**: Connection strengths between neurons (represented as weights in artificial networks)

### Architecture

**Input Layer**
- Receives the raw data/features
- Number of neurons equals the number of input features
- No computation occurs here, just data distribution

**Hidden Layers**
- One or more layers between input and output
- Perform computations and feature extraction
- Each neuron receives inputs, applies weights, and produces output
- Deep learning = networks with many hidden layers (typically 3+)

**Output Layer**
- Produces the final prediction/output
- Number of neurons depends on the task:
  - Binary classification: 1 neuron
  - Multi-class classification: n neurons (one per class)
  - Regression: 1 neuron (continuous value)

**Neuron Structure**
Each artificial neuron:
1. Receives inputs (x₁, x₂, ..., xₙ)
2. Multiplies each input by a weight (w₁, w₂, ..., wₙ)
3. Adds a bias term (b)
4. Applies an activation function: output = f(Σ(wᵢxᵢ) + b)

### Activation Functions

**Sigmoid**
- Maps values to range (0, 1)
- Useful for binary classification output layer
- Problem: vanishing gradient for extreme values

**Tanh (Hyperbolic Tangent)**
- Maps values to range (-1, 1)
- Zero-centered, often better than sigmoid
- Still suffers from vanishing gradient

**ReLU (Rectified Linear Unit)**
- f(x) = max(0, x)
- Most commonly used in hidden layers
- Computationally efficient
- Problem: dying ReLU (neurons output 0 and stop learning)

**Leaky ReLU**
- Allows small negative values: f(x) = max(αx, x) where α is small
- Addresses dying ReLU problem

**Softmax**
- Converts outputs to probability distribution
- Sum of all outputs equals 1
- Used for multi-class classification output layer

### Training Process

**Forward Propagation**
1. Input data passes through the network layer by layer
2. Each layer applies weights, bias, and activation functions
3. Network produces a prediction

**Loss Calculation**
- Compare prediction to actual value using a loss function
- Common loss functions:
  - Mean Squared Error (MSE) for regression
  - Cross-Entropy Loss for classification
  - Binary Cross-Entropy for binary classification

**Backpropagation**
1. Calculate gradient of loss with respect to each weight
2. Use chain rule from calculus to propagate errors backward
3. Determine how much each weight contributed to the error

**Weight Update (Optimization)**
- Update weights to reduce the loss
- Gradient Descent: weights = weights - learning_rate × gradient
- Variants:
  - Stochastic Gradient Descent (SGD)
  - Adam (Adaptive Moment Estimation)
  - RMSprop
  - AdaGrad

### Types of Neural Networks

**Feedforward Neural Networks (FNN)**
- Simplest type, information flows in one direction
- No cycles or loops
- Good for basic classification and regression

**Convolutional Neural Networks (CNN)**
- Specialized for processing grid-like data (images)
- Use convolutional layers to detect spatial patterns
- Excel at image recognition, object detection
- Architecture: Convolution → Pooling → Fully Connected

**Recurrent Neural Networks (RNN)**
- Have connections that form directed cycles
- Maintain internal state/memory
- Process sequences of inputs (time series, text)
- Problem: vanishing/exploding gradients

**Long Short-Term Memory (LSTM)**
- Special type of RNN
- Uses gates to control information flow
- Better at capturing long-term dependencies
- Applications: language modeling, speech recognition

**Transformer Networks**
- Use attention mechanisms instead of recurrence
- Process all positions simultaneously (parallel)
- State-of-the-art for NLP tasks
- Examples: BERT, GPT, T5

**Autoencoders**
- Learn compressed representations of data
- Encoder compresses, decoder reconstructs
- Used for dimensionality reduction, anomaly detection

**Generative Adversarial Networks (GAN)**
- Two networks compete: generator and discriminator
- Generator creates fake data, discriminator detects fakes
- Learn to generate realistic data
- Applications: image synthesis, style transfer

### Advantages
- Learn complex, non-linear relationships
- Automatic feature extraction (no manual engineering needed)
- Highly flexible and adaptable
- State-of-the-art performance on many tasks
- Scale well with more data and compute
- Can handle various data types (images, text, audio, structured)

### Challenges
- **Black box**: Difficult to interpret and explain decisions
- **Data hungry**: Require large amounts of training data
- **Computationally expensive**: Need significant compute resources
- **Hyperparameter tuning**: Many parameters to optimize
- **Overfitting**: Can memorize training data without proper regularization
- **Training instability**: Sensitive to initialization and learning rate
- **Long training times**: Can take days or weeks for large models

### Regularization Techniques
- **Dropout**: Randomly disable neurons during training
- **L1/L2 Regularization**: Add penalty for large weights
- **Early Stopping**: Stop training when validation performance degrades
- **Data Augmentation**: artificially increase training data variety
- **Batch Normalization**: Normalize layer inputs for stable training

### Applications
- **Computer Vision**: Image classification, object detection, facial recognition
- **Natural Language Processing**: Translation, sentiment analysis, chatbots
- **Speech Recognition**: Voice assistants, transcription
- **Healthcare**: Disease diagnosis, drug discovery, medical imaging
- **Finance**: Fraud detection, algorithmic trading, credit scoring
- **Autonomous Vehicles**: Perception, decision-making
- **Gaming**: AI opponents, procedural content generation
- **Recommendation Systems**: Personalized content suggestions

## Related
- [[Machine Learning]]
- [[Deep Learning]]
- [[Supervised Learning]]
- [[Convolutional Neural Networks]]
- [[Recurrent Neural Networks]]
- [[Transformer Networks]]
- [[Backpropagation]]
- [[Gradient Descent]]
- [[Linear Regression]]
- [[Decision Trees]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
