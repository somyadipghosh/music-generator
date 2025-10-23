<div align="center">

# 🎵 AI Music Generator 🎹

### *Generate Original Music Using Deep Learning*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.20%2B-orange.svg)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Stars](https://img.shields.io/github/stars/yourusername/music-generator?style=social)](https://github.com/yourusername/music-generator)

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%">

**An intelligent LSTM-based neural network that learns musical patterns from MIDI files and composes original music.**

[Features](#-features) • [Quick Start](#-quick-start) • [Installation](#-installation) • [Usage](#-usage) • [Demo](#-demo) • [Architecture](#-architecture) • [Documentation](#-documentation)

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%">

</div>

## 🌟 Features

<table>
<tr>
<td width="50%">

### 🧠 **Deep Learning Powered**
- Multi-layer LSTM architecture
- 512 units per layer
- Dropout regularization
- ~8-10M trainable parameters

</td>
<td width="50%">

### 🎼 **MIDI Processing**
- Reads any MIDI file format
- Extracts notes and chords
- Handles multiple instruments
- Exports to standard MIDI

</td>
</tr>
<tr>
<td width="50%">

### ⚙️ **Highly Customizable**
- Adjustable sequence length
- Temperature-based sampling
- Configurable model architecture
- Training checkpoints

</td>
<td width="50%">

### 📊 **Visualization Tools**
- Training progress graphs
- Note distribution analysis
- Model architecture diagrams
- Performance metrics

</td>
</tr>
</table>

## 📁 Project Structure

```bash
music-generator/
│
├── 🎹 Core Components
│   ├── music_generator.py           # Main MusicGenerator class with LSTM
│   ├── train.py                     # Model training script
│   ├── generate.py                  # Music generation script
│   └── demo.py                      # Quick demo (no training required)
│
├── 📊 Analysis & Visualization  
│   ├── visualize_training.py        # Training metrics visualization
│   ├── example_workflow.py          # Complete workflow example
│   └── music_generator_tutorial.ipynb  # Interactive Jupyter tutorial
│
├── 📖 Documentation
│   ├── README.md                    # You are here!
│   ├── QUICKSTART.md               # Quick start guide
│   ├── PROJECT_SUMMARY.md          # Detailed project overview
│   └── requirements.txt             # Python dependencies
│
├── 📂 Data & Models
│   ├── midi_songs/                 # 🎵 Training MIDI files
│   ├── models/                     # 💾 Saved trained models
│   ├── data/                       # 📝 Processed training data
│   └── output/                     # 🎼 Generated music output
│
└── .gitignore                      # Git ignore configuration
```

## 🚀 Quick Start

<div align="center">

### Get Started in 3 Easy Steps!

</div>

### Option 1: Instant Demo (30 seconds) ⚡

```bash
# Clone the repository
git clone https://github.com/yourusername/music-generator.git
cd music-generator

# Install dependencies
pip install -r requirements.txt

# Run instant demo (no training needed!)
python demo.py

# 🎵 Listen to output/demo_melody.mid
```

### Option 2: Train Your Own AI Composer 🧠

```bash
# Step 1: Add MIDI files to midi_songs/ or use samples from demo
python demo.py

# Step 2: Train the model (10-30 minutes)
python train.py

# Step 3: Generate AI music
python generate.py

# 🎼 Your AI-generated music is in output/generated_music.mid
```

### Option 3: Interactive Tutorial 📓

```bash
# Launch Jupyter notebook
jupyter notebook music_generator_tutorial.ipynb
```

<div align="center">
<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%">
</div>

## 💻 Installation

### Prerequisites

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **pip** (Python package manager)
- **Git** (optional, for cloning)

### Step-by-Step Installation

<details>
<summary><b>Windows</b></summary>

```powershell
# Clone repository
git clone https://github.com/yourusername/music-generator.git
cd music-generator

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import tensorflow; import music21; print('✓ Installation successful!')"
```

</details>

<details>
<summary><b>macOS / Linux</b></summary>

```bash
# Clone repository
git clone https://github.com/yourusername/music-generator.git
cd music-generator

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import tensorflow; import music21; print('✓ Installation successful!')"
```

</details>

### Dependencies

The project uses the following main libraries:

| Package | Version | Purpose |
|---------|---------|---------|
| TensorFlow | 2.20+ | Deep learning framework |
| Music21 | 9.1+ | MIDI processing and music theory |
| NumPy | 1.24+ | Numerical computations |
| Matplotlib | 3.8+ | Data visualization |
| IPython | 8.12+ | Interactive Python shell |

## 🎮 Usage

### 🎯 Quick Demo (No Training Required)

Perfect for testing the system instantly:

```bash
python demo.py
```

**What it does:**
- ✅ Creates 3 sample MIDI files in `midi_songs/`
- ✅ Generates a simple demo melody
- ✅ Saves output to `output/demo_melody.mid`
- ⏱️ Takes ~10 seconds

---

### 🎓 Full Workflow - Train Your AI

#### **Step 1: Prepare Training Data** 📚

Add MIDI files to the `midi_songs/` directory. The more diverse files, the better!

<details>
<summary><b>Where to find free MIDI files?</b></summary>

- 🎹 [Classical Piano MIDI](http://www.piano-midi.de/)
- 🎼 [FreeMIDI.org](https://freemidi.org/)
- 🎵 [MIDI World](http://www.midiworld.com/)
- 🎸 [BitMIDI](https://bitmidi.com/)
- 🎻 [Classical Archives](https://www.classicalarchives.com/)

**Tip:** Use 10-20 files of similar style for best results!

</details>

```bash
# Or use the demo samples
python demo.py  # Creates sample files automatically
```

---

#### **Step 2: Train the Model** 🧠

```bash
python train.py
```

<details>
<summary><b>What happens during training?</b></summary>

1. **Loading** - Parses all MIDI files in `midi_songs/`
2. **Extraction** - Extracts notes, chords, and musical patterns
3. **Preprocessing** - Creates sequences of 100 consecutive notes
4. **Building** - Constructs LSTM neural network
5. **Training** - Learns patterns (10-60 minutes)
6. **Saving** - Stores best model in `models/`

**Training Configuration:**
```python
Sequence Length: 100 notes
LSTM Layers: 3 × 512 units
Dropout Rate: 0.3 (prevents overfitting)
Optimizer: Adam
Loss: Categorical Crossentropy
Max Epochs: 100 (with early stopping)
Batch Size: 128
```

</details>

**Progress Tracking:**
- ⏱️ Time estimate: 10-60 minutes (depends on data size)
- 💾 Auto-saves best model during training
- 📊 Displays loss and accuracy metrics
- 🛑 Early stopping if no improvement

---

#### **Step 3: Generate Music** 🎼

```bash
python generate.py
```

**Interactive Prompts:**

1️⃣ **Number of notes** (default: 500)
   - 100-200 notes = ~30-60 seconds
   - 300-500 notes = ~2-3 minutes
   - 500-1000 notes = ~3-5 minutes

2️⃣ **Temperature** (default: 1.0)

| Temperature | Behavior | Use Case |
|-------------|----------|----------|
| 0.5 - 0.7 | 🎯 Conservative | Safe, training-like music |
| 0.8 - 1.0 | ⚖️ Balanced | **Recommended starting point** |
| 1.1 - 1.5 | 🎨 Creative | More variation, experimental |
| 1.6 - 2.0 | 🎲 Wild | Very random, chaotic |

**Example Output:**
```
Generating music...
Generated 50/500 notes
Generated 100/500 notes
...
✓ Music generation complete!
✓ MIDI file saved to: output/generated_music.mid
```

---

### 🔬 Advanced Usage

#### **Generate Multiple Variations**

```python
from music_generator import MusicGenerator

generator = MusicGenerator()
generator.load_model('models/music_generator_final.keras')

# Generate with different temperatures
for temp in [0.5, 1.0, 1.5, 2.0]:
    music = generator.generate_music(num_notes=300, temperature=temp)
    generator.create_midi(music, f'output/variation_{temp}.mid')
```

#### **Custom Training**

```python
from music_generator import MusicGenerator

# Initialize with custom sequence length
generator = MusicGenerator(sequence_length=150)

# Load your data
notes = generator.load_midi_files('midi_songs')

# Prepare sequences
network_input, network_output = generator.prepare_sequences(notes)

# Train with custom parameters
generator.build_model()
history = generator.train(
    network_input,
    network_output,
    epochs=200,
    batch_size=64
)

# Generate music
music = generator.generate_music(num_notes=1000, temperature=1.2)
generator.create_midi(music, 'output/my_composition.mid')
```

## 🏗️ Architecture

### Neural Network Structure

<div align="center">

```mermaid
graph TB
    A[Input: Sequence of 100 Notes] --> B[LSTM Layer 1<br/>512 Units]
    B --> C[Dropout 30%]
    C --> D[LSTM Layer 2<br/>512 Units]
    D --> E[Dropout 30%]
    E --> F[LSTM Layer 3<br/>512 Units]
    F --> G[Dropout 30%]
    G --> H[Dense Layer<br/>256 Units, ReLU]
    H --> I[Dropout 30%]
    I --> J[Output Layer<br/>Softmax]
    J --> K[Predicted Next Note]
    
    style A fill:#e1f5ff
    style B fill:#fff4e1
    style D fill:#fff4e1
    style F fill:#fff4e1
    style H fill:#ffe1f5
    style J fill:#e1ffe1
    style K fill:#e1ffe1
```

</div>

### 🔄 How It Works - Step by Step

<table>
<tr>
<td width="5%">1️⃣</td>
<td width="25%"><b>Data Processing</b></td>
<td>MIDI files → Notes & Chords extraction</td>
</tr>
<tr>
<td>2️⃣</td>
<td><b>Sequence Creation</b></td>
<td>Group notes into sequences of 100</td>
</tr>
<tr>
<td>3️⃣</td>
<td><b>Model Training</b></td>
<td>LSTM learns pattern: sequence → next note</td>
</tr>
<tr>
<td>4️⃣</td>
<td><b>Music Generation</b></td>
<td>Predict notes one by one iteratively</td>
</tr>
<tr>
<td>5️⃣</td>
<td><b>MIDI Export</b></td>
<td>Convert predictions → playable MIDI file</td>
</tr>
</table>

### 🧮 Model Specifications

| Component | Details |
|-----------|---------|
| **Architecture** | Sequential LSTM |
| **Input Shape** | (100, 1) - 100 note sequence |
| **LSTM Layers** | 3 layers × 512 units each |
| **Regularization** | Dropout (30%) after each layer |
| **Dense Layer** | 256 units with ReLU activation |
| **Output** | Vocabulary size with Softmax |
| **Total Parameters** | ~8-10 million (varies with vocab) |
| **Optimizer** | Adam |
| **Loss Function** | Categorical Crossentropy |

### 📊 Training Pipeline

```python
MIDI Files (.mid)
    ↓
Parse & Extract (music21)
    ↓
Notes List ["C4", "E4", "G4", ...]
    ↓
Create Sequences
    ↓
[C4, E4, G4, ..., A4] → [B4]  # 100 notes → predict next
    ↓
Normalize & Encode
    ↓
Train LSTM Network
    ↓
Save Best Model (.keras)
```

### 🎵 Generation Pipeline

```python
Load Trained Model
    ↓
Start with Random Sequence (100 notes)
    ↓
Predict Next Note
    ↓
Add to Sequence, Remove First Note
    ↓
Repeat (generate 500+ notes)
    ↓
Apply Temperature Sampling
    ↓
Convert to MIDI Format
    ↓
Save as .mid File
```

## Code Example

```python
from music_generator import MusicGenerator

# Initialize generator
generator = MusicGenerator(sequence_length=100)

# Load MIDI files
notes = generator.load_midi_files('midi_songs')

# Prepare training data
network_input, network_output = generator.prepare_sequences(notes)

# Build and train model
generator.build_model()
generator.train(network_input, network_output, epochs=100)

# Generate music
prediction = generator.generate_music(num_notes=500, temperature=1.0)
generator.create_midi(prediction, 'output/my_music.mid')
```

## 💡 Tips for Better Results

<details open>
<summary><b>🎯 Training Tips</b></summary>

- ✅ **Use 20+ MIDI files** - More data = better patterns
- ✅ **Keep similar genres** - Classical with classical, jazz with jazz
- ✅ **Train for 100+ epochs** - Patience pays off!
- ✅ **Monitor the loss** - Should decrease over time
- ✅ **Use early stopping** - Already built-in to prevent overfitting

</details>

<details open>
<summary><b>🎼 Generation Tips</b></summary>

- 🎵 **Start with temperature 1.0** - Balanced results
- 🎵 **Generate 300-500 notes** - Good length for evaluation
- 🎵 **Try multiple temperatures** - Compare outputs
- 🎵 **Experiment with sequence length** - 50-200 notes
- 🎵 **Generate multiple times** - Each run is unique!

</details>

<details open>
<summary><b>📊 Data Quality Tips</b></summary>

| Data Quality | Result Quality | Recommended Action |
|--------------|----------------|-------------------|
| 1-5 files | ⭐ Poor | Add more files |
| 6-10 files | ⭐⭐ Fair | Acceptable for testing |
| 11-20 files | ⭐⭐⭐ Good | Good for learning |
| 21-50 files | ⭐⭐⭐⭐ Great | Excellent results |
| 50+ files | ⭐⭐⭐⭐⭐ Excellent | Professional quality |

</details>

## Customization

### Change Model Architecture

Edit `music_generator.py` in the `build_model()` method:
```python
def build_model(self):
    model = keras.Sequential([
        # Modify layers here
        layers.LSTM(256, ...),  # Change unit count
        # Add/remove layers
    ])
```

### Adjust Training Parameters

Edit `train.py`:
```python
generator.train(
    network_input, 
    network_output,
    epochs=200,      # More epochs
    batch_size=64    # Different batch size
)
```

## Requirements

- Python 3.8+
- TensorFlow 2.15.0
- music21 9.1.0
- NumPy 1.24.3
- Matplotlib 3.8.0

## 🐛 Troubleshooting

<details>
<summary><b>❌ "No MIDI files found"</b></summary>

**Solutions:**
```bash
# Option 1: Use demo to create samples
python demo.py

# Option 2: Add your own MIDI files
# Place .mid or .midi files in midi_songs/ directory
```

</details>

<details>
<summary><b>❌ Training is very slow</b></summary>

**This is normal!** Neural networks take time. However:

- ⚡ Reduce epochs (try 20-50 for testing)
- ⚡ Use smaller batch size (try 64 instead of 128)
- ⚡ Start with fewer MIDI files (3-5 for quick test)
- ⚡ Reduce model size in `music_generator.py`

**Expected times:**
- 5 files, 20 epochs: ~5-10 minutes
- 10 files, 50 epochs: ~15-30 minutes
- 20 files, 100 epochs: ~30-60 minutes

</details>

<details>
<summary><b>❌ Generated music sounds random/chaotic</b></summary>

**Solutions:**
1. ✅ **Lower the temperature** (try 0.5-0.7)
2. ✅ **Train longer** (increase epochs to 100+)
3. ✅ **Use more training data** (add more MIDI files)
4. ✅ **Keep genre consistent** (don't mix classical with metal)
5. ✅ **Check training loss** (should be < 1.0)

</details>

<details>
<summary><b>❌ Out of memory error</b></summary>

**Solutions:**
```python
# In train.py, reduce batch size:
generator.train(
    network_input,
    network_output,
    epochs=100,
    batch_size=32  # Reduced from 128
)

# Or reduce model size in music_generator.py:
layers.LSTM(256, ...)  # Reduced from 512
```

</details>

<details>
<summary><b>❌ Model not found error</b></summary>

```bash
# You need to train first!
python train.py

# Then generate:
python generate.py
```

</details>

<details>
<summary><b>❌ ImportError: module not found</b></summary>

```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Verify installation
python -c "import tensorflow; import music21; print('OK')"
```

</details>

## 🎬 Demo

### Sample Output

Here's what you can create:

```bash
# Run the demo
python demo.py

# Output: 3 sample MIDI files + 1 demo melody
✓ midi_songs/sample_scale.mid
✓ midi_songs/sample_chords.mid  
✓ midi_songs/sample_melody.mid
✓ output/demo_melody.mid
```

### Expected Results

After training on classical piano MIDI files:

- 🎹 **Genre consistency**: Maintains musical style
- 🎵 **Harmonic structure**: Follows chord progressions
- 🎼 **Melodic patterns**: Creates recognizable melodies
- ⏱️ **Temporal coherence**: Proper rhythm and timing

---

## 🗺️ Roadmap

### ✅ Completed
- [x] LSTM-based music generation
- [x] MIDI file processing
- [x] Temperature-controlled sampling
- [x] Training checkpoints
- [x] Visualization tools
- [x] Interactive Jupyter notebook
- [x] Comprehensive documentation

### 🚧 In Progress
- [ ] Web-based interface
- [ ] Real-time generation API
- [ ] Multi-track support

### 🔮 Future Enhancements
- [ ] Transformer-based architecture
- [ ] Attention mechanisms
- [ ] Conditional generation (genre, mood, style)
- [ ] Music style transfer
- [ ] Different instrument support
- [ ] GAN-based generation
- [ ] Audio generation (not just MIDI)
- [ ] Music continuation (extend existing pieces)

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

<details>
<summary><b>Ways to Contribute</b></summary>

1. 🐛 **Report Bugs** - Open an issue with details
2. 💡 **Suggest Features** - Share your ideas
3. 📝 **Improve Documentation** - Fix typos, add examples
4. 🔧 **Submit Pull Requests** - Add features or fix bugs
5. ⭐ **Star the Repository** - Show your support!

</details>

### Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/yourusername/music-generator.git
cd music-generator

# Create a branch
git checkout -b feature/your-feature-name

# Make changes and test
python demo.py
python train.py

# Commit and push
git add .
git commit -m "Add: your feature description"
git push origin feature/your-feature-name

# Open a Pull Request
```

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License - Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

---

## 🙏 Acknowledgments

<table>
<tr>
<td align="center">
<img src="https://www.tensorflow.org/images/tf_logo_social.png" width="100"><br>
<b>TensorFlow</b><br>
Deep Learning Framework
</td>
<td align="center">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/115px-Python-logo-notext.svg.png" width="100"><br>
<b>Python</b><br>
Programming Language
</td>
<td align="center">
<img src="https://raw.githubusercontent.com/keras-team/keras/master/docs/templates/img/logo.png" width="100"><br>
<b>Keras</b><br>
Neural Network API
</td>
</tr>
</table>

**Special Thanks:**
- 🎼 **music21** team for excellent MIDI processing library
- 🧠 **TensorFlow/Keras** for deep learning framework
- 📚 Research papers on music generation and LSTM networks
- 🎵 Open-source MIDI file contributors
- 💻 All contributors and supporters

**Inspired by:**
- [The Unreasonable Effectiveness of RNNs](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) by Andrej Karpathy
- [GRUV: Algorithmic Music Generation](https://github.com/MattVitelli/GRUV)
- Music generation research at MIT and Google Magenta

---

## 📞 Contact & Support

<div align="center">

### Questions? Issues? Feedback?

[![GitHub Issues](https://img.shields.io/badge/GitHub-Issues-red?logo=github)](https://github.com/yourusername/music-generator/issues)
[![Discussions](https://img.shields.io/badge/GitHub-Discussions-blue?logo=github)](https://github.com/yourusername/music-generator/discussions)
[![Email](https://img.shields.io/badge/Email-Contact-green?logo=gmail)](mailto:your.email@example.com)

### Show Your Support

If this project helped you, please consider:

⭐ **Starring the repository**  
🐦 **Sharing on social media**  
💬 **Telling your friends**  
🤝 **Contributing code or ideas**

</div>

---

## 📊 Project Stats

<div align="center">

![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/music-generator)
![GitHub issues](https://img.shields.io/github/issues/yourusername/music-generator)
![GitHub pull requests](https://img.shields.io/github/issues-pr/yourusername/music-generator)
![GitHub code size](https://img.shields.io/github/languages/code-size/yourusername/music-generator)
![GitHub repo size](https://img.shields.io/github/repo-size/yourusername/music-generator)

</div>

---

<div align="center">

## 🎵 Happy Music Making! 🎹

**Made with ❤️ and Deep Learning**

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%">

[⬆ Back to Top](#-ai-music-generator-)

</div>
