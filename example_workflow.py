"""
Complete Example - Music Generator Workflow
This script demonstrates the entire workflow from start to finish
"""

import os
import sys


def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(text.center(70))
    print("=" * 70 + "\n")


def main():
    print_header("Music Generator - Complete Example")
    
    print("This script will guide you through the entire music generation process.")
    print("\nSteps:")
    print("1. Check prerequisites")
    print("2. Load/Create training data")
    print("3. Train the model")
    print("4. Generate music")
    print("5. Create variations with different temperatures")
    
    print("\n" + "-" * 70)
    input("Press Enter to continue...")
    
    # Step 1: Check prerequisites
    print_header("Step 1: Checking Prerequisites")
    
    try:
        import tensorflow as tf
        import music21
        import numpy as np
        print(f"✓ TensorFlow {tf.__version__} - OK")
        print(f"✓ Music21 - OK")
        print(f"✓ NumPy - OK")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("\nPlease run: pip install -r requirements.txt")
        return
    
    from music_generator import MusicGenerator
    
    # Step 2: Check for training data
    print_header("Step 2: Checking Training Data")
    
    midi_files = []
    if os.path.exists('midi_songs'):
        import glob
        midi_files = glob.glob('midi_songs/*.mid') + glob.glob('midi_songs/*.midi')
    
    if not midi_files:
        print("⚠️  No MIDI files found.")
        print("\nWould you like to create sample files for demonstration?")
        choice = input("(y/n): ").strip().lower()
        
        if choice == 'y':
            print("\nCreating sample MIDI files...")
            os.system('python demo.py')
            midi_files = glob.glob('midi_songs/*.mid')
        else:
            print("\nPlease add MIDI files to 'midi_songs/' directory and run again.")
            return
    
    print(f"✓ Found {len(midi_files)} MIDI files")
    for f in midi_files:
        print(f"  - {os.path.basename(f)}")
    
    # Step 3: Train the model
    print_header("Step 3: Training the Model")
    
    if os.path.exists('models/music_generator_final.keras'):
        print("⚠️  A trained model already exists.")
        print("\nOptions:")
        print("1. Use existing model (skip training)")
        print("2. Train a new model (overwrite existing)")
        
        choice = input("\nEnter your choice (1 or 2): ").strip()
        
        if choice == '2':
            print("\n" + "-" * 70)
            print("Starting training...")
            print("This may take 10-60 minutes depending on your data and hardware.")
            print("-" * 70)
            
            confirm = input("\nContinue? (y/n): ").strip().lower()
            if confirm == 'y':
                # Initialize generator
                generator = MusicGenerator(sequence_length=100)
                
                # Load MIDI files
                notes = generator.load_midi_files('midi_songs')
                
                if not notes or len(notes) < 100:
                    print("❌ Not enough notes for training.")
                    return
                
                # Prepare sequences
                network_input, network_output = generator.prepare_sequences(notes)
                
                # Build model
                generator.build_model()
                
                # Train
                history = generator.train(
                    network_input,
                    network_output,
                    epochs=50,  # Adjust as needed
                    batch_size=128
                )
                
                print("\n✓ Training complete!")
            else:
                print("Training cancelled.")
                return
        else:
            print("✓ Using existing model")
    else:
        print("No trained model found. Training is required.")
        print("\nThis may take 10-60 minutes depending on your data and hardware.")
        
        confirm = input("\nStart training? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Training cancelled.")
            return
        
        # Train new model
        generator = MusicGenerator(sequence_length=100)
        notes = generator.load_midi_files('midi_songs')
        
        if not notes or len(notes) < 100:
            print("❌ Not enough notes for training.")
            return
        
        network_input, network_output = generator.prepare_sequences(notes)
        generator.build_model()
        
        history = generator.train(
            network_input,
            network_output,
            epochs=50,
            batch_size=128
        )
        
        print("\n✓ Training complete!")
    
    # Step 4: Generate music
    print_header("Step 4: Generating Music")
    
    # Load model if not already loaded
    if 'generator' not in locals() or generator.model is None:
        generator = MusicGenerator(sequence_length=100)
        generator.load_model('models/music_generator_final.keras')
        
        # Load notes
        import pickle
        with open('data/notes', 'rb') as f:
            generator.notes = pickle.load(f)
        generator.pitchnames = sorted(set(generator.notes))
        generator.n_vocab = len(generator.pitchnames)
    
    print("Model loaded and ready!")
    print("\nHow many notes would you like to generate?")
    print("(Typical: 300-500 notes = ~2-3 minutes of music)")
    
    try:
        num_notes = int(input("Number of notes (default 500): ") or "500")
    except ValueError:
        num_notes = 500
    
    print("\nWhat temperature would you like to use?")
    print("0.5 = Very conservative (safe)")
    print("1.0 = Balanced (recommended)")
    print("1.5 = Creative")
    print("2.0 = Very experimental")
    
    try:
        temperature = float(input("\nTemperature (default 1.0): ") or "1.0")
    except ValueError:
        temperature = 1.0
    
    print(f"\n✓ Generating {num_notes} notes with temperature {temperature}...")
    
    prediction = generator.generate_music(num_notes=num_notes, temperature=temperature)
    output_file = 'output/generated_music.mid'
    generator.create_midi(prediction, output_file)
    
    print(f"\n✓ Music saved to: {output_file}")
    
    # Step 5: Create variations
    print_header("Step 5: Creating Variations (Optional)")
    
    print("Would you like to create variations with different temperatures?")
    choice = input("(y/n): ").strip().lower()
    
    if choice == 'y':
        temperatures = [0.5, 0.8, 1.2, 1.5]
        
        print(f"\nGenerating 4 variations with {num_notes // 2} notes each...")
        
        for temp in temperatures:
            print(f"  - Temperature {temp}...", end=" ")
            pred = generator.generate_music(num_notes=num_notes // 2, temperature=temp)
            out_file = f'output/variation_temp_{temp}.mid'
            generator.create_midi(pred, out_file)
            print("✓")
        
        print("\n✓ All variations created!")
        print("\nGenerated files:")
        print(f"  - {output_file} (main)")
        for temp in temperatures:
            print(f"  - output/variation_temp_{temp}.mid")
    
    # Final summary
    print_header("Complete! 🎉")
    
    print("Summary:")
    print(f"✓ Model: models/music_generator_final.keras")
    print(f"✓ Main output: {output_file}")
    print(f"✓ Notes generated: {num_notes}")
    print(f"✓ Temperature used: {temperature}")
    
    print("\nNext steps:")
    print("1. Open the MIDI file in a music player")
    print("2. Try different temperature values")
    print("3. Add more MIDI files and retrain")
    print("4. Experiment with the model architecture")
    
    print("\nThanks for using Music Generator! 🎵")
    print("=" * 70)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProcess interrupted by user.")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
