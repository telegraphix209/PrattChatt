---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [algorithm, regression, supervised-learning, linear-model]
category: concept
---

# Linear Regression

## Overview
Linear regression is a fundamental supervised learning algorithm that models the relationship between a dependent variable and one or more independent variables by fitting a linear equation to observed data. It is one of the simplest and most widely used predictive modeling techniques.

## Key Points
- Models relationship between variables using a linear equation
- Minimizes the sum of squared differences between predicted and actual values
- Foundation for many advanced regression techniques
- Works well for simple, interpretable models
- Assumes linear relationship between inputs and outputs

## Details

### Mathematical Foundation

**Simple Linear Regression**
For one independent variable:
```
y = β₀ + β₁x + ε
```
Where:
- y = dependent variable (prediction target)
- x = independent variable (feature)
- β₀ = intercept (value of y when x = 0)
- β₁ = slope (change in y for unit change in x)
- ε = error term (unexplained variance)

**Multiple Linear Regression**
For multiple independent variables:
```
y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε
```

### Training Process

**Ordinary Least Squares (OLS)**
The most common method finds the line that minimizes the sum of squared residuals (differences between observed and predicted values):

1. Initialize parameters (β coefficients)
2. Calculate predictions for all training examples
3. Compute the sum of squared errors
4. Adjust parameters to minimize this error
5. Repeat until convergence

**Gradient Descent**
For large datasets, iterative optimization methods like gradient descent are used:
1. Start with random parameter values
2. Calculate gradient (slope) of the error function
3. Update parameters in the direction that reduces error
4. Repeat until the error stops decreasing

### Assumptions

Linear regression relies on several key assumptions:
1. **Linearity**: Relationship between features and target is linear
2. **Independence**: Observations are independent of each other
3. **Homoscedasticity**: Constant variance of errors across all levels of features
4. **Normality**: Errors are normally distributed
5. **No multicollinearity**: Features are not highly correlated with each other

### Evaluation Metrics

**R-squared (R²)**
- Proportion of variance in the dependent variable explained by the model
- Range: 0 to 1 (higher is better)
- Also called coefficient of determination

**Mean Squared Error (MSE)**
- Average of squared differences between predicted and actual values
- Penalizes larger errors more heavily

**Root Mean Squared Error (RMSE)**
- Square root of MSE
- In the same units as the target variable (easier to interpret)

**Mean Absolute Error (MAE)**
- Average of absolute differences
- Less sensitive to outliers than MSE

### Advantages
- Simple to understand and implement
- Computationally efficient
- Highly interpretable (coefficients show feature importance)
- Works well for linear relationships
- Provides statistical inference (confidence intervals, p-values)
- Serves as baseline for more complex models

### Limitations
- Assumes linear relationships (often unrealistic)
- Sensitive to outliers
- Can underfit complex patterns
- Assumes independence of features
- Poor performance with non-linear data
- Can be affected by multicollinearity

### Regularization Techniques

**Ridge Regression (L2 Regularization)**
- Adds penalty term: λ × sum(β²)
- Shrinks coefficients but doesn't set them to zero
- Handles multicollinearity well

**Lasso Regression (L1 Regularization)**
- Adds penalty term: λ × sum(|β|)
- Can set some coefficients to exactly zero (feature selection)
- Creates simpler, more interpretable models

**Elastic Net**
- Combines L1 and L2 penalties
- Balances feature selection and coefficient shrinking
- Useful when features are correlated

### Applications
- House price prediction
- Sales forecasting
- Risk assessment in finance
- Medical outcome prediction
- Economic modeling
- Quality control in manufacturing
- A/B testing analysis

### Extensions
- **Polynomial Regression**: Fits non-linear relationships using polynomial features
- **Logistic Regression**: For classification problems (despite the name)
- **Generalized Linear Models**: Extends to non-normal distributions
- **Weighted Least Squares**: Handles heteroscedasticity

## Related
- [[Machine Learning]]
- [[Supervised Learning]]
- [[Regression]]
- [[Decision Trees]]
- [[Neural Networks]]
- [[Model Evaluation]]
- [[Overfitting]]
- [[Regularization]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
