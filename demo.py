"""
Demo script with sample MIDI generation (no training required)
This creates a simple melody to demonstrate the system without needing training data
"""

from music21 import stream, note, chord, instrument
import os
import random


def create_sample_midi_files():
    """Create sample MIDI files for demonstration"""
    os.makedirs('midi_songs', exist_ok=True)
    
    print("Creating sample MIDI files for demonstration...")
    
    # Sample 1: Simple C major scale melody
    s1 = stream.Stream()
    s1.append(instrument.Piano())
    notes_scale = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5']
    for pitch in notes_scale * 4:
        n = note.Note(pitch)
        n.quarterLength = 0.5
        s1.append(n)
    s1.write('midi', fp='midi_songs/sample_scale.mid')
    
    # Sample 2: Chord progression
    s2 = stream.Stream()
    s2.append(instrument.Piano())
    chord_progression = [
        ['C4', 'E4', 'G4'],
        ['F4', 'A4', 'C5'],
        ['G4', 'B4', 'D5'],
        ['C4', 'E4', 'G4']
    ]
    for chord_notes in chord_progression * 4:
        c = chord.Chord(chord_notes)
        c.quarterLength = 1.0
        s2.append(c)
    s2.write('midi', fp='midi_songs/sample_chords.mid')
    
    # Sample 3: Random melody
    s3 = stream.Stream()
    s3.append(instrument.Piano())
    pitches = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5', 'D5', 'E5']
    for _ in range(100):
        n = note.Note(random.choice(pitches))
        n.quarterLength = random.choice([0.25, 0.5, 1.0])
        s3.append(n)
    s3.write('midi', fp='midi_songs/sample_melody.mid')
    
    print("✓ Created 3 sample MIDI files in 'midi_songs' directory")


def create_simple_music():
    """Create a simple music file without neural network"""
    os.makedirs('output', exist_ok=True)
    
    print("\nCreating a simple demo melody...")
    
    s = stream.Stream()
    s.append(instrument.Piano())
    
    # Create a simple melody pattern
    melody_pattern = [
        'C4', 'E4', 'G4', 'C5', 'E5', 'C5', 'G4', 'E4',
        'D4', 'F4', 'A4', 'D5', 'F5', 'D5', 'A4', 'F4',
        'E4', 'G4', 'B4', 'E5', 'G5', 'E5', 'B4', 'G4',
        'C4', 'E4', 'G4', 'C5', 'G4', 'E4', 'C4'
    ]
    
    for pitch in melody_pattern:
        n = note.Note(pitch)
        n.quarterLength = 0.5
        s.append(n)
    
    output_file = 'output/demo_melody.mid'
    s.write('midi', fp=output_file)
    print(f"✓ Demo melody saved to: {output_file}")
    
    return output_file


def main():
    print("=" * 50)
    print("Music Generator Demo")
    print("=" * 50)
    print("\nThis demo will:")
    print("1. Create sample MIDI files")
    print("2. Generate a simple demo melody")
    print("\nFor full NN-based generation, run train.py first")
    print("=" * 50)
    
    # Create sample files
    create_sample_midi_files()
    
    # Create demo melody
    create_simple_music()
    
    print("\n" + "=" * 50)
    print("Demo complete!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Run 'python train.py' to train the neural network")
    print("2. Run 'python generate.py' to generate AI music")
    print("=" * 50)


if __name__ == "__main__":
    main()
