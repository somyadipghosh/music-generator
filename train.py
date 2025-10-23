"""
Training script for the Music Generator
"""

from music_generator import MusicGenerator
import os


def main():
    # Initialize the music generator
    generator = MusicGenerator(sequence_length=100)
    
    # Check if MIDI files exist
    midi_path = 'midi_songs'
    if not os.path.exists(midi_path):
        os.makedirs(midi_path)
        print(f"\n⚠️  Please add MIDI files to the '{midi_path}' directory and run again.")
        return
    
    # Load MIDI files and extract notes
    notes = generator.load_midi_files(midi_path)
    
    if notes is None or len(notes) < 100:
        print("\n⚠️  Not enough notes extracted. Please add more MIDI files.")
        return
    
    # Prepare training sequences
    network_input, network_output = generator.prepare_sequences(notes)
    
    # Build the model
    generator.build_model()
    
    # Train the model
    print("\n" + "=" * 50)
    print("Starting training...")
    print("=" * 50)
    
    history = generator.train(
        network_input, 
        network_output,
        epochs=100,
        batch_size=128
    )
    
    print("\n✓ Training complete!")
    print(f"✓ Model saved to 'models/music_generator_final.keras'")


if __name__ == "__main__":
    main()
