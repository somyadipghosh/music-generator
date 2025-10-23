# Contributing to Music Generator 🎵

First off, thank you for considering contributing to Music Generator! It's people like you that make this project better.

## 🤝 How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

**When reporting bugs, include:**
- 📝 Clear description of the issue
- 🔢 Steps to reproduce
- 💻 Your environment (OS, Python version, package versions)
- 📋 Error messages and logs
- 🎯 Expected vs actual behavior

**Example:**
```markdown
**Bug Description:**
Training crashes with OOM error

**Environment:**
- OS: Windows 11
- Python: 3.10
- TensorFlow: 2.20.0
- RAM: 8GB

**Steps to Reproduce:**
1. Add 50 MIDI files
2. Run `python train.py`
3. Crashes after epoch 5

**Error Message:**
```
tensorflow.python.framework.errors_impl.ResourceExhaustedError: OOM...
```
```

### 💡 Suggesting Features

We love feature suggestions! Please:

1. **Check existing issues** - Maybe it's already suggested
2. **Be specific** - Describe the feature in detail
3. **Explain the use case** - Why is this useful?
4. **Consider implementation** - How might this work?

**Example:**
```markdown
**Feature:** Multi-track MIDI generation

**Use Case:** 
Generate music with separate tracks for melody, harmony, and bass.

**Proposed Solution:**
Train separate models for each track or use a single model with track embeddings.

**Benefits:**
- More realistic compositions
- Better control over arrangement
- Professional-quality output
```

### 🔧 Pull Requests

#### Process:

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/music-generator.git
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Make your changes**
   - Write clean, documented code
   - Follow existing code style
   - Add tests if applicable
   - Update documentation

4. **Test your changes**
   ```bash
   python demo.py
   python -m pytest tests/  # if tests exist
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add: multi-track MIDI generation support"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```

7. **Open a Pull Request**
   - Describe what you changed and why
   - Reference related issues
   - Include screenshots/examples if relevant

#### Code Style Guidelines:

**Python Code:**
```python
# ✅ Good
def generate_music(self, num_notes=500, temperature=1.0):
    """
    Generate music using the trained model
    
    Args:
        num_notes: Number of notes to generate
        temperature: Sampling temperature (higher = more random)
    
    Returns:
        list: Generated notes/chords
    """
    # Implementation here
    pass

# ❌ Bad
def gen(n,t):
    # no docs, unclear names
    pass
```

**Documentation:**
- Use clear docstrings
- Add inline comments for complex logic
- Update README.md if adding features
- Include usage examples

**Commit Messages:**
```
✅ Good:
- Add: multi-track MIDI generation
- Fix: memory leak in training loop
- Update: README with new examples
- Refactor: improve sequence preprocessing

❌ Bad:
- fixed stuff
- update
- changes
```

## 🎯 Areas for Contribution

### 🌟 High Priority
- [ ] Web interface for easy use
- [ ] Pre-trained models for different genres
- [ ] Real-time generation API
- [ ] Multi-track support
- [ ] Performance optimizations

### 📚 Documentation
- [ ] Video tutorials
- [ ] More code examples
- [ ] Architecture diagrams
- [ ] Performance benchmarks
- [ ] Multilingual README

### 🧪 Testing
- [ ] Unit tests for core functions
- [ ] Integration tests
- [ ] Test with diverse MIDI files
- [ ] Performance testing

### 🎨 Features
- [ ] Transformer-based architecture
- [ ] Attention mechanisms
- [ ] Style transfer
- [ ] Conditional generation
- [ ] Audio export (not just MIDI)

### 🐛 Bug Fixes
- Check [Issues](https://github.com/yourusername/music-generator/issues)
- Fix reported bugs
- Improve error handling
- Memory optimization

## 📋 Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/music-generator.git
cd music-generator

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies (if any)
pip install pytest black flake8

# Run tests
python demo.py
```

## 🧪 Testing Guidelines

Before submitting a PR:

```bash
# 1. Test basic functionality
python demo.py

# 2. Test training (with small dataset)
python train.py

# 3. Test generation
python generate.py

# 4. Check code style (if using linters)
black music_generator.py
flake8 music_generator.py

# 5. Verify no broken imports
python -c "from music_generator import MusicGenerator; print('OK')"
```

## 📝 Documentation Standards

### Code Comments
```python
# ✅ Good comment
# Normalize input sequences to 0-1 range for better training stability
network_input = network_input / float(self.n_vocab)

# ❌ Bad comment
# divide by vocab
network_input = network_input / float(self.n_vocab)
```

### README Updates
- Add new features to Features section
- Update usage examples
- Include screenshots/GIFs for visual features
- Update table of contents if needed

### Docstrings
```python
def function_name(param1, param2):
    """
    Brief description (one line)
    
    Detailed description if needed (optional)
    
    Args:
        param1 (type): Description of param1
        param2 (type): Description of param2
    
    Returns:
        return_type: Description of return value
    
    Raises:
        ExceptionType: When this exception occurs
    
    Example:
        >>> obj.function_name(value1, value2)
        expected_output
    """
    pass
```

## 🎯 Priorities

### What We Need Most:
1. 🐛 Bug fixes and stability improvements
2. 📚 Documentation and examples
3. 🧪 Tests and quality assurance
4. ✨ Feature enhancements
5. 🎨 UI/UX improvements

### What to Avoid:
- ❌ Breaking changes without discussion
- ❌ Undocumented code
- ❌ Untested features
- ❌ Large refactors without prior approval
- ❌ Duplicate functionality

## 🤔 Questions?

- 💬 Open a [Discussion](https://github.com/yourusername/music-generator/discussions)
- 📧 Email: your.email@example.com
- 🐛 Report issues: [GitHub Issues](https://github.com/yourusername/music-generator/issues)

## 🌟 Recognition

Contributors will be:
- ✅ Listed in README.md
- ✅ Mentioned in release notes
- ✅ Appreciated in commit messages
- ✅ Given credit in documentation

## 📜 Code of Conduct

### Our Pledge
We pledge to make participation in our project a harassment-free experience for everyone.

### Our Standards
- ✅ Be respectful and inclusive
- ✅ Welcome diverse perspectives
- ✅ Give and receive constructive feedback
- ✅ Focus on what's best for the community
- ❌ No harassment or trolling
- ❌ No insulting or derogatory comments
- ❌ No personal or political attacks

## 🎉 Thank You!

Every contribution, no matter how small, is valuable. Whether it's:
- 🐛 Fixing a typo
- 📝 Improving documentation
- 🔧 Adding a feature
- 💬 Helping others in discussions
- ⭐ Starring the repository

**You make this project better!** 🎵

---

<div align="center">

**Ready to contribute? Let's make music together!** 🎹

[Open an Issue](https://github.com/yourusername/music-generator/issues) • [Start a Discussion](https://github.com/yourusername/music-generator/discussions) • [Submit a PR](https://github.com/yourusername/music-generator/pulls)

</div>
