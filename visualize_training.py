"""
Visualize training progress and model architecture
"""

import matplotlib.pyplot as plt
import numpy as np
import os
from tensorflow import keras


def plot_training_history(history_file='models/training_history.npy'):
    """
    Plot training history (loss and accuracy)
    
    Args:
        history_file: Path to saved training history
    """
    if not os.path.exists(history_file):
        print("No training history found. Train the model first.")
        return
    
    history = np.load(history_file, allow_pickle=True).item()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
    
    # Plot loss
    ax1.plot(history['loss'], label='Training Loss', linewidth=2)
    ax1.set_xlabel('Epoch', fontsize=12)
    ax1.set_ylabel('Loss', fontsize=12)
    ax1.set_title('Model Loss Over Time', fontsize=14, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot accuracy
    if 'accuracy' in history:
        ax2.plot(history['accuracy'], label='Training Accuracy', linewidth=2, color='green')
        ax2.set_xlabel('Epoch', fontsize=12)
        ax2.set_ylabel('Accuracy', fontsize=12)
        ax2.set_title('Model Accuracy Over Time', fontsize=14, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('output/training_history.png', dpi=300, bbox_inches='tight')
    print("✓ Training history plot saved to: output/training_history.png")
    plt.show()


def visualize_model_architecture(model_path='models/music_generator_final.keras'):
    """
    Display model architecture summary
    
    Args:
        model_path: Path to the saved model
    """
    if not os.path.exists(model_path):
        print("No trained model found. Train the model first.")
        return
    
    model = keras.models.load_model(model_path)
    
    print("\n" + "=" * 60)
    print("MODEL ARCHITECTURE")
    print("=" * 60)
    model.summary()
    
    # Count parameters
    total_params = model.count_params()
    print("\n" + "=" * 60)
    print(f"Total Parameters: {total_params:,}")
    print("=" * 60)
    
    # Try to create a visual diagram
    try:
        keras.utils.plot_model(
            model,
            to_file='output/model_architecture.png',
            show_shapes=True,
            show_layer_names=True,
            rankdir='TB',
            expand_nested=True,
            dpi=96
        )
        print("\n✓ Model architecture diagram saved to: output/model_architecture.png")
    except Exception as e:
        print(f"\n⚠️  Could not create visual diagram: {e}")
        print("   (Install graphviz to enable this feature)")


def analyze_generated_music(midi_file='output/generated_music.mid'):
    """
    Analyze and visualize generated music
    
    Args:
        midi_file: Path to the MIDI file to analyze
    """
    if not os.path.exists(midi_file):
        print("No generated music found. Generate music first.")
        return
    
    from music21 import converter
    
    print("\nAnalyzing generated music...")
    
    try:
        midi = converter.parse(midi_file)
        notes = []
        
        for element in midi.flat.notes:
            from music21 import note, chord
            if isinstance(element, note.Note):
                notes.append(str(element.pitch))
            elif isinstance(element, chord.Chord):
                notes.append('.'.join(str(n) for n in element.pitches))
        
        print(f"\n✓ Total notes/chords: {len(notes)}")
        print(f"✓ Unique notes/chords: {len(set(notes))}")
        print(f"✓ Duration: ~{len(notes) * 0.5 / 60:.2f} minutes")
        
        # Count note frequencies
        from collections import Counter
        note_counts = Counter(notes)
        
        # Plot note distribution
        plt.figure(figsize=(15, 6))
        top_notes = dict(note_counts.most_common(20))
        plt.bar(range(len(top_notes)), list(top_notes.values()), color='steelblue')
        plt.xticks(range(len(top_notes)), list(top_notes.keys()), rotation=45, ha='right')
        plt.xlabel('Notes/Chords', fontsize=12)
        plt.ylabel('Frequency', fontsize=12)
        plt.title('Top 20 Most Frequent Notes in Generated Music', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig('output/note_distribution.png', dpi=300, bbox_inches='tight')
        print("\n✓ Note distribution plot saved to: output/note_distribution.png")
        plt.show()
        
    except Exception as e:
        print(f"Error analyzing music: {e}")


def main():
    print("=" * 60)
    print("Music Generator - Visualization Tools")
    print("=" * 60)
    
    print("\nWhat would you like to visualize?")
    print("1. Training history (loss/accuracy)")
    print("2. Model architecture")
    print("3. Generated music analysis")
    print("4. All of the above")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == '1':
        plot_training_history()
    elif choice == '2':
        visualize_model_architecture()
    elif choice == '3':
        analyze_generated_music()
    elif choice == '4':
        plot_training_history()
        visualize_model_architecture()
        analyze_generated_music()
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
