# Quick Start Guide 🚀

## Installation

```powershell
# Install dependencies
pip install tensorflow numpy music21 matplotlib IPython
```

## 3 Ways to Use the Music Generator

### Option 1: Quick Demo (No Training) ⚡

Try it out immediately without training:

```powershell
python demo.py
```

This creates sample MIDI files and generates a simple melody in the `output/` folder.

### Option 2: Train with Sample Data 📚

Use the provided sample MIDI files:

```powershell
# Step 1: Run demo to create sample files
python demo.py

# Step 2: Train the model (takes 10-30 minutes)
python train.py

# Step 3: Generate AI music
python generate.py
```

When prompted in `generate.py`:
- **Number of notes**: 500 (or any number)
- **Temperature**: 1.0 (0.5 = safe, 1.5 = creative, 2.0 = experimental)

### Option 3: Train with Your Own Music 🎵

```powershell
# Step 1: Add your MIDI files to midi_songs/
# (Download from freemidi.org, classicalpiano.com, etc.)

# Step 2: Train
python train.py

# Step 3: Generate
python generate.py
```

## File Structure

```
music-generator/
├── demo.py              # Quick demo (no training)
├── train.py             # Train the neural network
├── generate.py          # Generate music with trained model
├── visualize_training.py # Visualize results
├── music_generator.py   # Main class (you can import this)
├── midi_songs/          # Put your MIDI files here
├── models/              # Trained models saved here
├── output/              # Generated music appears here
└── data/                # Processed training data
```

## What Each Script Does

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `demo.py` | Creates sample files + simple melody | First time, testing installation |
| `train.py` | Trains the LSTM neural network | Before generating AI music |
| `generate.py` | Generates music using trained model | After training is complete |
| `visualize_training.py` | Shows graphs and stats | Analyze training/results |

## Understanding Temperature

The temperature parameter controls creativity:

- **0.5-0.7**: Very conservative, stays close to training data
- **0.8-1.0**: Balanced, good starting point (default: 1.0)
- **1.1-1.5**: More creative and experimental
- **1.6-2.0**: Very random, may sound chaotic

## Typical Workflow

```powershell
# 1. First time setup
python demo.py                    # Creates sample files

# 2. Train (wait 10-30 minutes)
python train.py

# 3. Generate music
python generate.py               # Follow prompts

# 4. Listen to output/generated_music.mid

# 5. Want different results? Run again with different temperature
python generate.py
```

## Tips for Best Results

### For Training:
- Use at least 10-20 MIDI files
- Keep files in the same musical style
- More data = better results
- Training can take 10-60 minutes depending on data size

### For Generation:
- Start with temperature 1.0
- Generate 300-500 notes for ~2-3 minute pieces
- If output is too repetitive, increase temperature
- If output is too chaotic, decrease temperature

## Common Commands

```powershell
# Quick demo
python demo.py

# Train with default settings
python train.py

# Generate 500 notes, temperature 1.0
python generate.py

# Visualize everything
python visualize_training.py
```

## Troubleshooting

**No MIDI files found**
→ Run `python demo.py` to create samples, or add your own to `midi_songs/`

**Model not found**
→ Run `python train.py` first

**Training takes forever**
→ Normal! Neural networks need time. Grab a coffee ☕

**Generated music sounds weird**
→ Try different temperature values or train with more data

## Output Files

After running, check these files:

- `output/generated_music.mid` - Your AI-generated music
- `output/demo_melody.mid` - Simple demo melody
- `models/music_generator_final.keras` - Trained model
- `output/training_history.png` - Training graphs (if visualized)

## Playing MIDI Files

MIDI files can be opened with:
- **Windows**: Windows Media Player, VLC, or online players
- **Online**: onlinesequencer.net, midiplayer.ehubsoft.net
- **Software**: MuseScore, Audacity, GarageBand

## Next Steps

1. ✓ Run `python demo.py`
2. ✓ Listen to `output/demo_melody.mid`
3. ✓ Add more MIDI files to `midi_songs/`
4. ✓ Run `python train.py`
5. ✓ Run `python generate.py`
6. ✓ Experiment with different temperatures
7. ✓ Share your AI music! 🎉

---

**Need Help?** Check `README.md` for detailed documentation.
