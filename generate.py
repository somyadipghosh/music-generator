"""
Script to generate music using a trained model
"""

from music_generator import MusicGenerator
import os
import sys


def main():
    # Check if model exists
    model_path = 'models/music_generator_final.keras'
    
    if not os.path.exists(model_path):
        print("❌ No trained model found!")
        print("Please train the model first by running: python train.py")
        return
    
    # Initialize generator
    generator = MusicGenerator(sequence_length=100)
    
    # Load the trained model
    generator.load_model(model_path)
    
    # Load notes
    try:
        import pickle
        with open('data/notes', 'rb') as filepath:
            generator.notes = pickle.load(filepath)
        generator.pitchnames = sorted(set(generator.notes))
        generator.n_vocab = len(generator.pitchnames)
    except FileNotFoundError:
        print("❌ Notes file not found!")
        print("Please train the model first by running: python train.py")
        return
    
    print("\n" + "=" * 50)
    print("Music Generation Settings")
    print("=" * 50)
    
    # Get user input
    try:
        num_notes = int(input("Number of notes to generate (default 500): ") or "500")
        temperature = float(input("Temperature (0.5-2.0, default 1.0): ") or "1.0")
    except ValueError:
        print("Using default values...")
        num_notes = 500
        temperature = 1.0
    
    # Generate music
    print("\n" + "=" * 50)
    print("Generating music...")
    print("=" * 50 + "\n")
    
    prediction_output = generator.generate_music(
        num_notes=num_notes,
        temperature=temperature
    )
    
    # Create MIDI file
    output_file = 'output/generated_music.mid'
    generator.create_midi(prediction_output, output_file)
    
    print("\n" + "=" * 50)
    print("✓ Music generation complete!")
    print(f"✓ MIDI file saved to: {output_file}")
    print("=" * 50)


if __name__ == "__main__":
    main()
