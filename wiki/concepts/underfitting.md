---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [underfitting, model-complexity, bias, generalization]
category: concept
---

# Underfitting

## Overview
Underfitting occurs when a machine learning model is too simple to capture the underlying patterns in the data, resulting in poor performance on both training and test data. The model fails to learn the relationship between inputs and outputs, missing important trends and relationships.

## Key Points
- Model performs poorly on both training and test data
- Happens when model is too simple for the data complexity
- High bias: makes strong assumptions that don't match reality
- Misses important patterns and relationships
- Addressed by increasing model complexity or adding features

## Details

### What is Underfitting?

Underfitting is like a student who didn't study enough and fails both practice problems and the actual exam. The model has:
- **High training error**: Performs poorly on training data
- **High test error**: Performs poorly on unseen data
- **High bias**: Makes overly simplistic assumptions
- **Poor capacity**: Cannot represent the true underlying function

### Causes of Underfitting

**Model Too Simple**
- Linear model for non-linear data
- Decision tree with max depth of 2
- Neural network with too few neurons
- Not enough parameters to capture complexity

**Insufficient Features**
- Missing important predictive features
- Features don't contain enough information
- Need feature engineering or additional data sources

**Over-Regularization**
- Regularization penalty too strong
- Weights forced too close to zero
- Model complexity excessively constrained
- Lambda (λ) parameter set too high

**Limited Training Time**
- Neural network training stopped too early
- Optimization hasn't converged
- Learning rate too small
- Not enough epochs/iterations

**Inappropriate Model Choice**
- Using linear regression for complex non-linear relationships
- Using shallow trees for intricate decision boundaries
- Wrong algorithm for the problem type

### Detecting Underfitting

**Learning Curves**
- Both training and validation errors are high
- Training error plateaus at a high value
- Small or no gap between training and validation performance
- Model has converged but to a poor solution

**Performance Metrics**
- Low accuracy on training set (e.g., 60% when random chance is 50%)
- High error rates (MSE, MAE) on training data
- Poor R² score indicating little variance explained

**Model Capacity Analysis**
- More complex models show significantly better performance
- Adding features improves results substantially
- Model cannot fit even simple patterns in data

### Solutions to Underfitting

**1. Increase Model Complexity**

- **Neural Networks**:
  - Add more layers (increase depth)
  - Add more neurons per layer (increase width)
  - Use more sophisticated architectures (CNN, RNN, transformers)

- **Decision Trees**:
  - Increase maximum depth
  - Reduce minimum samples per split
  - Allow more complex splits

- **Polynomial Regression**:
  - Increase polynomial degree
  - Add interaction terms
  - Include polynomial features

**2. Feature Engineering**

- **Add More Features**:
  - Collect additional relevant data
  - Create derived features
  - Use domain knowledge

- **Feature Transformation**:
  - Polynomial features
  - Log transformations
  - Interaction terms
  - Binning continuous variables

- **Feature Selection**:
  - Remove irrelevant features that add noise
  - Keep only informative features
  - Use feature importance scores

**3. Reduce Regularization**

- Decrease regularization strength (λ)
- Use weaker penalty terms
- Allow model to have larger weights
- Try different regularization types (L1 vs. L2)

**4. Train Longer**

- Increase number of training epochs
- Allow optimization to converge
- Use appropriate learning rate
- Monitor convergence curves

**5. Use Different Algorithms**

- Switch to more powerful models:
  - Linear → Polynomial → Neural Network
  - Decision Tree → Random Forest → Gradient Boosting
  - Simple → Ensemble methods

**6. Ensemble Methods**

- Combine multiple simple models
- Boosting: Sequentially correct errors
- Bagging: Average multiple models
- Stacking: Meta-learner combines predictions

### Underfitting vs. Overfitting

| Aspect | Underfitting | Overfitting |
|--------|-------------|-------------|
| Training Error | High | Low |
| Test Error | High | High |
| Model Complexity | Too low | Too high |
| Bias | High | Low |
| Variance | Low | High |
| Solution | Increase complexity | Decrease complexity |

### The Bias-Variance Tradeoff

Underfitting represents the high-bias end of the spectrum:
- **High bias** = underfitting (model too simple)
- **High variance** = overfitting (model too complex)
- **Goal**: Find optimal complexity that minimizes total error

Total Error = Bias² + Variance + Irreducible Error

### Practical Examples

**Example 1: Housing Price Prediction**
- **Underfitting**: Using only square footage to predict price (misses location, bedrooms, age)
- **Solution**: Add more features, use non-linear model

**Example 2: Image Classification**
- **Underfitting**: Linear classifier for complex image patterns
- **Solution**: Use convolutional neural networks

**Example 3: Time Series Forecasting**
- **Underfitting**: Simple average for seasonal data
- **Solution**: Use models that capture seasonality (ARIMA, LSTM)

### Finding the Right Balance

**Iterative Approach**:
1. Start with simple model (baseline)
2. Check if underfitting (high training error)
3. If yes, increase complexity
4. Monitor validation performance
5. Stop when validation error starts increasing (overfitting begins)
6. Find the sweet spot

**Cross-Validation**:
- Use k-fold cross-validation
- Test different model complexities
- Choose complexity with best validation performance
- Ensure results are consistent across folds

**Learning Curves**:
- Plot error vs. training set size
- Plot error vs. model complexity
- Identify optimal complexity level
- Guide decisions on data collection vs. model complexity

### When Underfitting is Acceptable

Sometimes underfitting is intentional:
- **Baseline models**: Simple models for comparison
- **Interpretability**: Prefer simple, explainable models
- **Resource constraints**: Limited compute power
- **Real-time requirements**: Need fast predictions
- **Regulatory requirements**: Must use transparent models

## Related
- [[Machine Learning]]
- [[Overfitting]]
- [[Bias-Variance Tradeoff]]
- [[Model Evaluation]]
- [[Model Complexity]]
- [[Feature Engineering]]
- [[Regularization]]
- [[Neural Networks]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
