---
created: 2026-04-19
updated: 2026-04-19
sources: 1
tags: [algorithm, decision-trees, supervised-learning, classification]
category: concept
---

# Decision Trees

## Overview
Decision trees are versatile machine learning algorithms that use a flowchart-like tree structure for decision-making. Each internal node represents a test on a feature, each branch represents the outcome of that test, and each leaf node represents a class label (for classification) or a value (for regression).

## Key Points
- Tree-based model that mimics human decision-making process
- Can handle both classification and regression tasks
- Highly interpretable and easy to visualize
- No assumptions about data distribution required
- Prone to overfitting without proper pruning

## Details

### Structure

**Root Node**
- The topmost node representing the entire dataset
- Splits into two or more homogeneous sets based on the most significant feature

**Internal/Decision Nodes**
- Represent tests on specific features
- Split data based on feature values
- Continue splitting until stopping criteria are met

**Branches**
- Represent the outcome of a node test
- Connect parent nodes to child nodes
- Define the decision paths

**Leaf/Terminal Nodes**
- Final nodes that don't split further
- Represent the predicted class (classification) or value (regression)
- Contain the decision outcome

### How It Works

**Training Process**
1. Start with the root node containing all training data
2. Select the best feature to split the data using a splitting criterion
3. Create branches for each possible value of the selected feature
4. Split the data according to the branches
5. Recursively repeat steps 2-4 for each child node
6. Stop when stopping criteria are met (max depth, min samples, etc.)

**Prediction Process**
1. Start at the root node
2. Evaluate the feature test at the current node
3. Follow the branch corresponding to the test outcome
4. Repeat until reaching a leaf node
5. Return the prediction at the leaf node

### Splitting Criteria

**Gini Impurity** (Classification)
- Measures the probability of misclassifying a randomly chosen element
- Ranges from 0 (pure) to 1 (impure)
- Lower Gini impurity indicates better splits
- Formula: Gini = 1 - Σ(pᵢ²) where pᵢ is the probability of class i

**Information Gain / Entropy** (Classification)
- Based on information theory concepts
- Entropy measures the amount of uncertainty or disorder
- Information gain measures the reduction in entropy
- Higher information gain indicates better splits
- Formula: Entropy = -Σ(pᵢ × log₂(pᵢ))

**Variance Reduction** (Regression)
- Measures the reduction in variance after a split
- Chooses splits that minimize variance within child nodes
- Aims to create homogeneous groups

### Advantages
- **Interpretability**: Easy to understand and explain to non-technical stakeholders
- **Visualization**: Can be visualized as a tree diagram
- **No preprocessing needed**: Handles both numerical and categorical data
- **Non-parametric**: No assumptions about data distribution
- **Feature selection**: Automatically identifies important features
- **Handles non-linear relationships**: Captures complex patterns
- **Fast prediction**: Quick inference once trained

### Disadvantages
- **Overfitting**: Tends to create complex trees that don't generalize well
- **Instability**: Small changes in data can result in different tree structure
- **Bias toward features with more levels**: Favors features with many unique values
- **Greedy algorithm**: Makes locally optimal choices that may not be globally optimal
- **Poor performance with imbalanced data**: May create biased trees
- **High variance**: Sensitive to training data variations

### Controlling Overfitting

**Pre-pruning (Early Stopping)**
Stop tree growth before it perfectly fits the training data:
- **Max depth**: Limit the maximum depth of the tree
- **Min samples split**: Minimum samples required to split a node
- **Min samples leaf**: Minimum samples required at a leaf node
- **Max features**: Maximum number of features to consider for splitting

**Post-pruning**
Allow tree to grow fully, then remove branches that provide little power:
- **Cost complexity pruning**: Balance tree complexity against performance
- **Reduced error pruning**: Remove nodes that don't improve validation performance
- **Rule post-pruning**: Convert tree to rules, then prune rules

### Ensemble Methods

Decision trees are often used in ensemble methods to improve performance:

**Random Forest**
- Builds multiple decision trees on random subsets of data
- Each tree votes for a prediction (classification) or averages (regression)
- Reduces overfitting and variance
- More robust than individual trees

**Gradient Boosting**
- Builds trees sequentially, each correcting errors of previous trees
- Combines weak learners into a strong learner
- Examples: XGBoost, LightGBM, CatBoost
- Often achieves state-of-the-art performance

**Bagging (Bootstrap Aggregating)**
- Trains multiple trees on bootstrapped samples
- Averages predictions to reduce variance

### Applications
- Medical diagnosis systems
- Credit risk assessment
- Customer churn prediction
- Fraud detection
- Quality control in manufacturing
- Loan approval systems
- Marketing campaign targeting
- Recommendation systems

### Hyperparameters to Tune
- **max_depth**: Maximum depth of the tree
- **min_samples_split**: Minimum samples to split a node
- **min_samples_leaf**: Minimum samples at leaf nodes
- **criterion**: Splitting criterion (gini, entropy)
- **max_features**: Maximum features to consider
- **class_weight**: Handle imbalanced classes

## Related
- [[Machine Learning]]
- [[Supervised Learning]]
- [[Random Forest]]
- [[Gradient Boosting]]
- [[Overfitting]]
- [[Model Evaluation]]
- [[Linear Regression]]
- [[Neural Networks]]

## Sources
- [[Machine Learning Fundamentals - Source Summary]]
