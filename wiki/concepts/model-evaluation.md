---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [evaluation, metrics, validation, model-selection]
category: concept
---

# Model Evaluation

## Overview
Model evaluation encompasses the techniques and metrics used to assess how well a machine learning model performs on unseen data. Proper evaluation ensures that models generalize well beyond training data and provides insights into their strengths, weaknesses, and areas for improvement.

## Key Points
- Essential for assessing model generalization to new data
- Uses train/test splits and cross-validation techniques
- Different metrics for different tasks (classification vs. regression)
- Helps detect overfitting and underfitting
- Guides model selection and hyperparameter tuning

## Details

### Data Splitting Strategies

**Train/Test Split**
- **Training set** (60-80%): Used to train the model
- **Testing set** (20-40%): Used to evaluate final model performance
- Data should be randomly split and representative of overall distribution
- Stratified splitting maintains class proportions in classification tasks

**Train/Validation/Test Split**
- **Training set** (60%): Model training
- **Validation set** (20%): Hyperparameter tuning, model selection
- **Testing set** (20%): Final evaluation (used only once)
- Prevents overfitting to test data during tuning

**K-Fold Cross-Validation**
1. Divide data into K equal folds (typically K=5 or K=10)
2. For each fold:
   - Train on K-1 folds
   - Validate on the remaining fold
3. Average performance across all K iterations
4. Provides robust estimate of model performance
5. Uses all data for both training and validation

**Stratified K-Fold**
- Maintains class distribution in each fold
- Important for imbalanced datasets
- Ensures each fold is representative

**Leave-One-Out Cross-Validation (LOOCV)**
- K equals the number of data points
- Train on n-1 samples, test on 1 sample
- Repeat for all samples
- Computationally expensive but thorough

**Time Series Split**
- For temporal data where order matters
- Train on past data, test on future data
- Prevents data leakage from future to past

### Classification Metrics

**Confusion Matrix**
A table showing:
- **True Positives (TP)**: Correctly predicted positive
- **True Negatives (TN)**: Correctly predicted negative
- **False Positives (FP)**: Incorrectly predicted positive (Type I error)
- **False Negatives (FN)**: Incorrectly predicted negative (Type II error)

**Accuracy**
- Formula: (TP + TN) / (TP + TN + FP + FN)
- Proportion of correct predictions
- **Limitation**: Misleading for imbalanced datasets

**Precision**
- Formula: TP / (TP + FP)
- Proportion of positive identifications that were actually correct
- Answers: "When it predicts positive, how often is it correct?"
- Important when false positives are costly (e.g., spam detection)

**Recall (Sensitivity, True Positive Rate)**
- Formula: TP / (TP + FN)
- Proportion of actual positives that were identified correctly
- Answers: "Of all actual positives, how many did it find?"
- Important when false negatives are costly (e.g., disease detection)

**F1 Score**
- Formula: 2 × (Precision × Recall) / (Precision + Recall)
- Harmonic mean of precision and recall
- Balances both metrics
- Useful for imbalanced datasets

**Specificity (True Negative Rate)**
- Formula: TN / (TN + FP)
- Proportion of actual negatives correctly identified
- Complementary to recall

**ROC Curve (Receiver Operating Characteristic)**
- Plots True Positive Rate vs. False Positive Rate at various thresholds
- Visualizes trade-off between sensitivity and specificity

**AUC-ROC (Area Under ROC Curve)**
- Single number summarizing ROC curve performance
- Range: 0 to 1 (1 = perfect, 0.5 = random)
- Threshold-independent measure

**Precision-Recall Curve**
- Plots precision vs. recall at various thresholds
- Better for imbalanced datasets than ROC

### Regression Metrics

**Mean Absolute Error (MAE)**
- Formula: (1/n) × Σ|y_actual - y_predicted|
- Average of absolute differences
- Easy to interpret (same units as target)
- Less sensitive to outliers

**Mean Squared Error (MSE)**
- Formula: (1/n) × Σ(y_actual - y_predicted)²
- Average of squared differences
- Penalizes larger errors more heavily
- Differentiable (useful for optimization)

**Root Mean Squared Error (RMSE)**
- Formula: √MSE
- Square root of MSE
- Same units as target variable
- More interpretable than MSE

**R-squared (R², Coefficient of Determination)**
- Proportion of variance in target explained by model
- Range: -∞ to 1 (1 = perfect fit, 0 = predicts mean, negative = worse than mean)
- Easy to interpret as percentage of variance explained

**Adjusted R-squared**
- Adjusts R² for number of predictors
- Penalizes unnecessary complexity
- Better for comparing models with different features

**Mean Absolute Percentage Error (MAPE)**
- Formula: (100%/n) × Σ|(y_actual - y_predicted) / y_actual|
- Expressed as percentage
- Easy to interpret
- Problematic when actual values are close to zero

### Evaluation Best Practices

**Avoid Data Leakage**
- Ensure test data doesn't influence training
- Preprocessing (scaling, imputation) should be fit on training data only
- Time-based splits for temporal data
- Be careful with feature engineering

**Use Multiple Metrics**
- No single metric tells the whole story
- Choose metrics aligned with business objectives
- Consider both precision and recall, not just accuracy

**Cross-Validation**
- More reliable than single train/test split
- Reduces variance in performance estimates
- Essential for small datasets

**Baseline Comparison**
- Compare against simple baselines:
  - Predict majority class (classification)
  - Predict mean/median (regression)
  - Simple models (linear regression, decision trees)

**Statistical Significance**
- Use statistical tests to compare models
- Ensure differences aren't due to random chance
- Consider confidence intervals

**Error Analysis**
- Examine where model makes mistakes
- Identify patterns in errors
- Guide improvements and feature engineering

### Common Pitfalls

**Overfitting to Test Set**
- Repeatedly testing and tuning on same test set
- Solution: Use separate validation set, limit test set evaluations

**Imbalanced Data**
- Accuracy can be misleading (99% accuracy on 99/1 split is trivial)
- Solution: Use precision, recall, F1, AUC-PR

**Data Leakage**
- Information from test set influences training
- Solution: Careful pipeline design, temporal splits

**Selection Bias**
- Test set not representative of real-world data
- Solution: Proper sampling, stratification

**Multiple Comparisons Problem**
- Testing many models and choosing best by chance
- Solution: Statistical corrections, hold-out final test set

## Related
- [[Machine Learning]]
- [[Supervised Learning]]
- [[Overfitting]]
- [[Underfitting]]
- [[Cross-Validation]]
- [[Linear Regression]]
- [[Decision Trees]]
- [[Neural Networks]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
