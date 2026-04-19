---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [machine-learning, supervised-learning, classification, regression]
category: concept
---

# Supervised Learning

## Overview
Supervised learning is a machine learning paradigm that uses labeled training data to learn a mapping function from inputs to outputs. The algorithm is trained on input-output pairs, enabling it to predict outputs for new, unseen inputs with known accuracy.

## Key Points
- Requires labeled training data (input-output pairs)
- Two main types: classification (categorical) and regression (continuous)
- Most common and widely applied ML paradigm
- Performance can be directly measured against known labels
- Examples include spam detection, image recognition, and price prediction

## Details

### How It Works
Supervised learning algorithms learn from examples where both the input data and the correct output are provided. During training, the algorithm makes predictions, compares them to the actual labels, and adjusts its internal parameters to minimize errors. Once trained, it can make predictions on new, unseen data.

### Types of Supervised Learning

**Classification**
- Predicts categorical/discrete outputs
- Assigns inputs to predefined classes or categories
- Examples:
  - Email spam detection (spam vs. not spam)
  - Image recognition (cat vs. dog vs. bird)
  - Medical diagnosis (disease present vs. absent)
- Common algorithms: Logistic Regression, Support Vector Machines, Random Forests, Neural Networks

**Regression**
- Predicts continuous/numerical outputs
- Estimates relationships between variables
- Examples:
  - House price prediction based on features
  - Temperature forecasting
  - Stock price estimation
- Common algorithms: Linear Regression, Polynomial Regression, Decision Trees, Neural Networks

### Training Process
1. **Data Collection**: Gather labeled examples
2. **Data Splitting**: Divide into training and testing sets
3. **Model Training**: Algorithm learns from training data
4. **Evaluation**: Test model on unseen data
5. **Tuning**: Adjust hyperparameters to improve performance
6. **Deployment**: Use model for real-world predictions

### Evaluation Metrics

**For Classification:**
- Accuracy: Overall correctness
- Precision: True positives / (True positives + False positives)
- Recall: True positives / (True positives + False negatives)
- F1 Score: Harmonic mean of precision and recall
- ROC-AUC: Area under the receiver operating characteristic curve

**For Regression:**
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)
- R-squared (coefficient of determination)

### Advantages
- Clear performance measurement
- Well-understood algorithms
- Wide range of applications
- Direct feedback during training

### Limitations
- Requires large amounts of labeled data (expensive to create)
- May not generalize well to scenarios outside training data
- Risk of learning biases present in labeled data
- Computationally intensive for large datasets

### Real-World Applications
- Email spam filters
- Credit scoring systems
- Medical image analysis
- Speech recognition
- Sentiment analysis
- Fraud detection

## Related
- [[Machine Learning]]
- [[Unsupervised Learning]]
- [[Reinforcement Learning]]
- [[Classification]]
- [[Regression]]
- [[Model Evaluation]]
- [[Neural Networks]]
- [[Decision Trees]]
- [[Linear Regression]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
