# Supplementary Methods

## Supplementary Method S1. F5 multimodal analytical framework

This exploratory framework is reported for completeness only. It is not part of the
study's claims, and its cross-validated performance does not support predictive use.


### Training data curation

Training labels were derived from the AD differential expression analyses described above:

- **DAA-specific class** (n = 100): Top 100 lncRNAs by negative log₂ fold-change in the Astro_6-SEAAD-vs-other differential expression, FDR < 0.05.
- **Global-down class** (n = 100): Top 100 lncRNAs by negative log₂ fold-change in the AD donor-level pseudobulk dementia-vs-normal differential expression (FDR < 0.01), excluding any overlap with the DAA-specific class.
- **Pan-neuroinflammation up class** (n = 50): Top 50 lncRNAs by positive log₂ fold-change in the AD pseudobulk differential expression.
- **Negative controls** (n = 250): Random sample (random_state = 42) from lncRNAs with FDR > 0.5 in the AD pseudobulk differential expression, excluding any overlap with the above three classes.

For each lncRNA, the canonical transcript cDNA sequence was retrieved from Ensembl REST [24] via the `/lookup/id` and `/sequence/id` batch endpoints. Sequences were truncated to 1,022 nucleotides for compatibility with RNA-FM's 1,024-token context window (after addition of [CLS] and [SEP] tokens).

### Feature extraction

Three feature modalities were computed per lncRNA:

1. **Sequence embedding**: Mean-pooled token-level representations from RNA-FM [31] (640 dimensions), via the `multimolecule/rnafm` checkpoint on Hugging Face Hub (https://huggingface.co/multimolecule/rnafm), distributed under the original RNA-FM MIT license. Mean-pooling was chosen over [CLS]-token extraction because RNA-FM's masked-language-modeling pretraining objective does not heavily train a [CLS] aggregator. Inference used PyTorch [32] with Apple Metal Performance Shaders (MPS) acceleration on Apple M1 hardware.

2. **Secondary structure features**: Computed via ViennaRNA RNAfold [33], yielding minimum free energy (MFE), MFE per nucleotide (length-normalized), paired-base ratio (proportion of nucleotides in `(` or `)` pairing notation), and structure length.

3. **Sequence-derived turnover proxy features**: GC content (proportion of G + C nucleotides) and log-transformed transcript length, motivated by the described correlation of these features with mammalian RNA half-life [34].

For ablation analyses, additional 3-mer frequency features (64 dimensions) were also computed.

### Classification and evaluation

Gradient Boosting Classifier and Logistic Regression models from scikit-learn [35] were trained with five-fold stratified cross-validation, using scikit-learn default hyperparameters. The purpose of this analysis was to compare relative modality effectiveness across feature sets, not to maximize absolute predictive performance; hyperparameter tuning was therefore deliberately omitted to keep modality comparisons on equal footing. Features were standardized via StandardScaler in a sklearn Pipeline. Cross-validation folds were generated with `random_state = 42` for reproducibility. Performance was assessed by receiver operating characteristic area under the curve (ROC AUC) for binary tasks and accuracy for multi-class tasks.

Three classification tasks were evaluated:
- **Task 1**: Pan-neuroinflammation (DAA-specific + Global-down + Pan-UP, n = 250) vs Negative (n = 250).
- **Task 2**: Four-class classification (DAA / Global / UP / Negative).
- **Task 3**: DAA-specific (n = 100) vs other pan-neuroinflammation (n = 150) within the pan-neuroinflammation subset.

For each task, ablation across modality combinations (sequence-only, structure-only, turnover-only, and pairwise/full combinations) was performed to assess modality-specific contributions.

### Cross-modal attention F5 (M6 ablation)

To test whether learned cross-modal fusion improves over feature concatenation, a deep fine-tuned variant of F5 was additionally implemented in PyTorch. The architecture consisted of: (i) the RNA-FM model (multimolecule/rnafm) with selective unfreezing of the last two transformer encoder layers (~6M trainable parameters of the 99M total), (ii) an auxiliary feature projection layer mapping the six structure+turnover features to the 640-dimensional sequence embedding space, (iii) an 8-head multi-head cross-attention module with the auxiliary projection as query and RNA-FM token representations (with attention masking) as key/value, (iv) layer normalization with residual connection, and (v) a two-layer multi-layer perceptron (MLP) classification head with ReLU activation and dropout 0.3. Models were trained with AdamW (learning rate 1 × 10⁻⁴) for three epochs, batch size 4, with cross-entropy loss. Five-fold stratified cross-validation was performed identically to the classical pipeline. This experiment was executed on the Google Colab Free tier (NVIDIA T4 GPU, 16 GB VRAM) using the multimolecule library (https://huggingface.co/multimolecule/rnafm).
