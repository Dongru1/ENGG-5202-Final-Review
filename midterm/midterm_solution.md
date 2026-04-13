# ELEG5202 Pattern Recognition  
## Midterm Examination Solution

---

# Question 1. Multiple choices (30 points, 2 points each)

## (1) Which of the following changes would commonly cause an SVM's margin \(1/\|w\|\) to shrink?

- A: Soft margin SVM: increasing the value of \(C\)
- B: Hard margin SVM: adding a sample point that violates the margin
- C: Soft margin SVM: decreasing the value of \(C\)
- D: Hard margin SVM: adding a new feature to each sample point

**Solution:** B, C

---

## (2) ROC analysis of 5 binary classifiers

We do an ROC analysis of 5 binary classifiers \(C_1, C_2, C_3, C_4, C_5\) trained on the training points \(X_{\text{train}}\) and labels \(y_{\text{train}}\). We compute their true positive and false positive rates on the validation points \(X_{\text{val}}\) and labels \(y_{\text{val}}\) and plot them in the ROC space.

In \(X_{\text{val}}\) and \(y_{\text{val}}\), there are \(n_p\) points in class “positive” and \(n_n\) points in class “negative.” We use a 0-1 loss.

- A: If \(n_p = n_n\), \(C_2\) is the classifier with the highest validation accuracy.
- B: If \(n_p = n_n\), all five classifiers have higher validation accuracy than any random classifier.
- C: There exists some \(n_p\) and \(n_n\) such that \(C_1\) is the classifier with the highest validation accuracy.
- D: There exists some \(n_p\) and \(n_n\) such that \(C_3\) is the classifier with the highest validation accuracy.

**Solution:** A, B, C

---

## (3) Which of the following statements about overfitting and underfitting in Logit Regression and SVM is NOT correct?

- A. Logistic Regression with high model complexity (e.g., high-degree polynomial features) is prone to overfitting if not properly regularized.
- B. SVM with a very small regularization parameter \(C\) may lead to underfitting by allowing too many training errors.
- C. Using too many support vectors in SVM typically indicates overfitting, as the model becomes too complex.
- D. Adding more training data generally reduces both overfitting in Logistic Regression and underfitting in SVM.

**Solution:** D

---

## (4) Naive Bayes posterior probability

In a Naïve Bayes classifier, given that the prior probabilities for both classes are 0.5, and the feature conditional probabilities are as follows:

For class \(+\):

- \(P(X_1=1 \mid +)=0.6\)
- \(P(X_2=0 \mid +)=0.4\)

For class \(-\):

- \(P(X_1=1 \mid -)=0.4\)
- \(P(X_2=0 \mid -)=0.6\)

Assuming feature independence, what is the posterior probability that a new sample with features \((X_1=1, X_2=0)\) belongs to class \(+\)?

- A. 0.25
- B. 0.5
- C. 0.75
- D. 0.8

**Solution:** B

---

## (5) Which of the following statements about decision trees are correct?

- A. Decision trees are prone to overfitting, especially when they grow deep enough to perfectly fit the training data.
- B. Pruning is a common technique used to reduce overfitting in decision trees.
- C. Decision trees are sensitive to the scaling of input features.
- D. In a decision tree, each internal node can only split into exactly two child nodes.

**Solution:** A, B

---

## (6) Select the true statements about Bayes decision theory.

- A: The risk for a decision rule is the average loss over the training points that are in class \(C\).
- B: The Bayes decision boundary between two classes, if you’re using the 0-1 loss, is the set of points \(x\) where \(P(X=x \mid Y=0)=P(X=x \mid Y=1)\).
- C: If the Bayes risk is nonzero in a two-class classification problem, then the distributions for each class must overlap.
- D: There exists a loss function for which the Bayes decision rule might select the class with lower posterior probability.

**Solution:** C, D

---

## (7) At a university, 15% of undergraduate students smoke, while 23% of graduate students smoke.

If one-fifth of all students are graduate students and the rest are undergraduates, what is the probability that a randomly selected student who smokes is a graduate student?

- A. 0.20
- B. 0.23
- C. 0.277
- D. 0.15

**Solution:** C

---

## (8) Which of the following statements are true about logistic regression?

- A: If the points are linearly separable (with a positive margin), then logistic regression (with suitable optimization software) can find a decision boundary with zero training error.
- B: The logistic cost function can be directly applied to three-class classification.
- C: If we don’t use regularization, the logistic regression cost function might have infinitely many minimizers.
- D: Logistic regression with quadratic features produces the same decision boundary as a quadratic discriminant analysis (QDA) model.

**Solution:** A, C

---

## (9) Which of the following statements are true about ROC curves for binary classification?

- A: They are monotonically non-decreasing.
- B: The area under a ROC curve is always at least 0.5.
- C: The ideal classifier has a ROC curve that passes through the top left corner at coordinate \((0, 1)\).
- D: ROC curves are a practical aid to choosing a loss function.

**Solution:** A, C, D

---

## (10) Which of the following statements about supervised learning and unsupervised learning are correct?

- A: Support Vector Machines (SVM) can only be used for classification tasks in supervised learning.
- B: Naive Bayes classifiers require the assumption of conditional independence among features given the class label.
- C: Decision trees can be used for both classification and regression tasks within supervised learning.
- D: Unsupervised learning methods, such as clustering, can be applied to discover hidden structures in data that has no labeled outcomes.

**Solution:** B, C, D

---

## (11) Which of the following is/are true regarding an SVM?

- A. For two-dimensional data points, the separating hyperplane learnt by a linear SVM will be a straight line.
- B. In theory, a Gaussian kernel SVM can model any complex separating hyperplane.
- C. For every kernel function used in a SVM, one can obtain an equivalent closed-form basis expansion.
- D. Overfitting in an SVM is a function of number of support vectors.

**Solution:** A, B, D

---

## (12) In decision tree algorithms, the main differences between classification trees and regression trees are:

- A. Classification trees can predict categories, regression trees can predict numerical values.
- B. Classification trees use information entropy, regression trees use information gain.
- C. Classification trees only make predictions at leaf nodes, regression trees make predictions at each internal node and leaf node.
- D. Classification trees only use categorical features, regression trees only use numerical features.

**Solution:** A, C

---

## (13) For a two-class classification problem, we use an SVM classifier and obtain the following separating hyperplane. We have marked 4 instances of the training data. Identify the point which will have the most impact on the shape of the boundary on its removal.

- A. 1
- B. 2
- C. 3
- D. 4

**Solution:** A

---

## (14) Regarding logistic regression, which of the following statements are correct?

- A. Logistic regression is a linear model used to solve regression problems and can predict arbitrary real-valued outputs.
- B. Logistic regression typically uses cross-entropy as the loss function, not mean squared error (MSE).
- C. Logistic regression maps a linear combination to the \((0,1)\) interval via the Sigmoid function, which can be directly interpreted as the probability that a sample belongs to the positive class.
- D. Logistic regression is an unsupervised learning method and does not require labeled data for training.

**Solution:** B, C

---

## (15) Which of the following statements about the Naive Bayes classifier are correct?

- A. Naive Bayes is based on Bayes' theorem and assumes that features are conditionally independent given the class label.
- B. Naive Bayes can handle continuous features, but it usually assumes they follow a Gaussian distribution.
- C. Naive Bayes is a generative model that explicitly models the joint probability distribution \(P(X,Y)\).
- D. In text classification tasks, Naive Bayes can only use the Bag-of-Words representation and cannot use TF-IDF features.

**Solution:** A, B, C

---

# Question 2 (10 points)

Considering the training examples in Table, where \(X\), \(Y\), and \(Z\) are attributes.

## (a)
Construct a two-level decision tree using the greedy algorithm, with entropy as the criterion for division. Just present the final decision tree.

## (b)
For the deduced tree, what are the error rates of all the leaf nodes?

**Solution:**

- **(a)** TODO: The original training table and decision tree figure are missing from the pasted text.
- **(b)** TODO: The leaf-node error rates depend on the missing table/tree above.

---

# Question 3 (15 points)

Considering the training examples shown in Table for a binary classification problem.

## (a)
What is the entropy of this collection of training examples with respect to the positive and negative classes?

**Solution:**  
There are 5 negative classes and 4 positive classes.

\[
H(S)= -\frac{4}{9}\log_2\frac{4}{9} - \frac{5}{9}\log_2\frac{5}{9} = 0.9911
\]

## (b)
For \(a_3\), which is a continuous attribute, compute the information gain for every possible binary split.

Sorted \(a_3\) values with their classes:

- 1.0(+)
- 3.0(-)
- 4.0(+)
- 4.0(+)
- 5.0(-)
- 6.0(-)
- 7.0(-)
- 7.0(+)
- 8.0(-)

Candidate split points:

- 2.0
- 3.5
- 4.0
- 4.5
- 5.5
- 6.5
- 7.0
- 7.5

Overall entropy:

\[
H(S)\approx 0.990
\]

Result: The best binary split for \(a_3\) is

\[
a_3 \le 4.0
\]

with an information gain of approximately \(0.229\).

## (c)
What is the best split (between \(a_1\) and \(a_2\)) according to the Gini index?

**Solution:**  
TODO: The full Gini-index calculation is missing from the pasted text.

---

# Question 4 (15 points)

Consider a data set with three examples. For example \(i\), \(x^{(i)}\) is the value of the input feature and \(t^{(i)}\) is the value of the target.

We will fit a ridge regression model to the data above resulting in one weight \(w\) and one bias term \(b\).

Recall that in vector notation (with the bias term incorporated into the design matrix via concatenation into a vector of all 1s), this corresponds to training with

\[
\mathcal{J}(\mathbf{w}) =
\frac{1}{2}\|X\mathbf{w}-\mathbf{t}\|^2 +
\frac{\lambda}{2}\|\mathbf{w}\|^2
\]

Derive the gradient descent update rule using the parameter values below:

- \(w=-1\)
- \(b=2\)
- \(\alpha=0.1\)
- \(\lambda=0.6\)

Leave your answer in the form:

\[
b \leftarrow Ab + B,\qquad
w \leftarrow Cw + D
\]

**Solution:**  
TODO: The actual three-example data table is missing from the pasted text, so the full numeric update cannot be reconstructed exactly.

General derivation:

\[
\frac{\partial \mathcal{J}}{\partial w}
=
\sum_i (wx^{(i)} + b - t^{(i)})x^{(i)} + \lambda w
\]

\[
\frac{\partial \mathcal{J}}{\partial b}
=
\sum_i (wx^{(i)} + b - t^{(i)})
\]

Gradient descent updates:

\[
w \leftarrow w - \alpha \frac{\partial \mathcal{J}}{\partial w}
\]

\[
b \leftarrow b - \alpha \frac{\partial \mathcal{J}}{\partial b}
\]

---

# Question 5 (15 points)

About \(2/3\) of your email is spam so you downloaded an open source spam filter based on word occurrences that uses the Naive Bayes classifier.

Assume you collected the following regular and spam mails to train the classifier, and only three words are informative for this classification.

## (a)
You find that the spam filter uses a prior \(p(\text{spam})=0.1\). Explain (in one sentence) why this might be sensible.

**Solution:**  
It is worse for regular emails to be classified as spam than it is for spam email to be classified as regular email.

## (b)
Give the following model parameters when estimated as maximum-likelihood with add-one smoothing.

Preserved parameters from pasted text:

\[
P(\text{study}\mid \text{regular})=\frac{2}{3}
\]

\[
P(\text{free}\mid \text{spam})=\frac{9}{10}
\]

\[
P(\text{free}\mid \text{regular})=\frac{1}{3}
\]

\[
P(\text{money}\mid \text{spam})=\frac{1}{2}
\]

\[
P(\text{money}\mid \text{regular})=\frac{1}{3}
\]

TODO:
- \(P(\text{study}\mid \text{spam})\) is missing from the pasted text.
- The original training-email table is missing.

## (c)
Based on the prior and conditional probabilities above, give the model probability \(P(\text{spam}\mid s)\) that the sentence \(s=\) “money for psychology study” is spam.

**Solution:**  
TODO: Full posterior calculation is not preserved in the pasted text.

## (d)
What should be the value of the prior \(p(\text{spam})\) if we would like the above sentence to have probability 0.5 of being spam?

Set

\[
P(\text{spam}\mid s)=0.5
\]

Then

\[
0.5 =
\frac{p/200}{p/200 + (1-p)\times 4/27}
\]

So

\[
\frac{p}{200} = \frac{4(1-p)}{27}
\]

\[
27p = 800(1-p)
\]

\[
27p = 800 - 800p
\]

\[
827p = 800
\]

\[
p \approx 0.9674
\]

---

# Question 6 (15 points)

Recall that a maximum margin classifier, also known as a hard-margin support vector machine (SVM), takes \(n\) training points

\[
X_1, X_2, \dots, X_n \in \mathbb{R}^d
\]

with labels

\[
y_1, y_2, \dots, y_n \in \{+1,-1\}
\]

and finds parameters

\[
w \in \mathbb{R}^d,\quad \alpha \in \mathbb{R}
\]

that satisfy the constraints

\[
y_i(X_i \cdot w + \alpha)\ge 1,\quad \forall i\in \{1,\dots,n\}
\]

For parts (a) and (b), consider the following training points. Circles are classified as positive examples with label \(+1\) and triangles are classified as negative examples with label \(-1\).

**Solution:**  
TODO: The figure and full sub-questions are missing from the pasted text.