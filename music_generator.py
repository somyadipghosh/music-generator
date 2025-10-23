"""
Music Generator using LSTM Neural Network
This script creates and trains a neural network to generate music sequences.
"""

import numpy as np
import pickle
import os
from tensorflow import keras
from tensorflow.keras import layers
from music21 import converter, instrument, note, chord, stream
import glob


class MusicGenerator:
    def __init__(self, sequence_length=100):
        """
        Initialize the Music Generator
        
        Args:
            sequence_length: Length of sequences for training
        """
        self.sequence_length = sequence_length
        self.model = None
        self.notes = []
        self.pitchnames = None
        self.n_vocab = None
        
    def load_midi_files(self, data_path='midi_songs'):
        """
        Load MIDI files and extract notes
        
        Args:
            data_path: Path to directory containing MIDI files
        """
        print("Loading MIDI files...")
        notes = []
        
        # Search for MIDI files
        midi_files = glob.glob(f"{data_path}/*.mid") + glob.glob(f"{data_path}/*.midi")
        
        if not midi_files:
            print(f"No MIDI files found in {data_path}")
            return None
        
        print(f"Found {len(midi_files)} MIDI files")
        
        for file in midi_files:
            try:
                print(f"Parsing {file}...")
                midi = converter.parse(file)
                
                # Get all notes and chords from the MIDI file
                notes_to_parse = None
                
                try:
                    # If file has instrument parts
                    parts = instrument.partitionByInstrument(midi)
                    if parts:
                        notes_to_parse = parts.parts[0].recurse()
                    else:
                        notes_to_parse = midi.flat.notes
                except:
                    notes_to_parse = midi.flat.notes
                
                for element in notes_to_parse:
                    if isinstance(element, note.Note):
                        # If it's a note, store the pitch
                        notes.append(str(element.pitch))
                    elif isinstance(element, chord.Chord):
                        # If it's a chord, encode it as notes separated by dots
                        notes.append('.'.join(str(n) for n in element.normalOrder))
                        
            except Exception as e:
                print(f"Error parsing {file}: {str(e)}")
                continue
        
        self.notes = notes
        print(f"Extracted {len(notes)} notes/chords")
        
        # Save notes for later use
        with open('data/notes', 'wb') as filepath:
            pickle.dump(notes, filepath)
        
        return notes
    
    def prepare_sequences(self, notes=None):
        """
        Prepare the sequences used by the Neural Network
        
        Args:
            notes: List of notes to prepare sequences from
        """
        if notes is None:
            notes = self.notes
            
        if not notes:
            raise ValueError("No notes to prepare sequences from")
        
        # Get all pitch names
        pitchnames = sorted(set(notes))
        self.pitchnames = pitchnames
        self.n_vocab = len(pitchnames)
        
        print(f"Unique notes/chords: {self.n_vocab}")
        
        # Create a dictionary to map pitches to integers
        note_to_int = dict((note, number) for number, note in enumerate(pitchnames))
        
        network_input = []
        network_output = []
        
        # Create input sequences and corresponding outputs
        for i in range(0, len(notes) - self.sequence_length):
            sequence_in = notes[i:i + self.sequence_length]
            sequence_out = notes[i + self.sequence_length]
            network_input.append([note_to_int[char] for char in sequence_in])
            network_output.append(note_to_int[sequence_out])
        
        n_patterns = len(network_input)
        print(f"Created {n_patterns} training patterns")
        
        # Reshape input for LSTM [samples, time steps, features]
        network_input = np.reshape(network_input, (n_patterns, self.sequence_length, 1))
        # Normalize input
        network_input = network_input / float(self.n_vocab)
        
        # One-hot encode the output
        network_output = keras.utils.to_categorical(network_output)
        
        return network_input, network_output
    
    def build_model(self):
        """
        Build the LSTM neural network model
        """
        print("Building model...")
        
        model = keras.Sequential([
            layers.LSTM(
                512,
                input_shape=(self.sequence_length, 1),
                return_sequences=True
            ),
            layers.Dropout(0.3),
            layers.LSTM(512, return_sequences=True),
            layers.Dropout(0.3),
            layers.LSTM(512),
            layers.Dropout(0.3),
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(self.n_vocab, activation='softmax')
        ])
        
        model.compile(
            loss='categorical_crossentropy',
            optimizer='adam',
            metrics=['accuracy']
        )
        
        self.model = model
        print("Model built successfully!")
        print(model.summary())
        
        return model
    
    def train(self, network_input, network_output, epochs=100, batch_size=128):
        """
        Train the neural network
        
        Args:
            network_input: Input sequences
            network_output: Target outputs
            epochs: Number of training epochs
            batch_size: Batch size for training
        """
        if self.model is None:
            self.build_model()
        
        # Create checkpoints directory
        os.makedirs('models', exist_ok=True)
        
        # Define callbacks
        checkpoint = keras.callbacks.ModelCheckpoint(
            'models/weights-improvement-{epoch:02d}-{loss:.4f}.keras',
            monitor='loss',
            verbose=1,
            save_best_only=True,
            mode='min'
        )
        
        early_stopping = keras.callbacks.EarlyStopping(
            monitor='loss',
            patience=10,
            restore_best_weights=True
        )
        
        callbacks_list = [checkpoint, early_stopping]
        
        # Train the model
        print("Starting training...")
        history = self.model.fit(
            network_input,
            network_output,
            epochs=epochs,
            batch_size=batch_size,
            callbacks=callbacks_list,
            verbose=1
        )
        
        # Save final model
        self.model.save('models/music_generator_final.keras')
        print("Training complete!")
        
        return history
    
    def load_model(self, model_path='models/music_generator_final.keras'):
        """
        Load a trained model
        
        Args:
            model_path: Path to the saved model
        """
        print(f"Loading model from {model_path}...")
        self.model = keras.models.load_model(model_path)
        print("Model loaded successfully!")
        
    def generate_music(self, num_notes=500, temperature=1.0):
        """
        Generate music using the trained model
        
        Args:
            num_notes: Number of notes to generate
            temperature: Sampling temperature (higher = more random)
        """
        if self.model is None:
            raise ValueError("No model loaded. Train or load a model first.")
        
        if not self.notes or not self.pitchnames:
            # Try to load notes from file
            try:
                with open('data/notes', 'rb') as filepath:
                    self.notes = pickle.load(filepath)
                self.pitchnames = sorted(set(self.notes))
                self.n_vocab = len(self.pitchnames)
            except:
                raise ValueError("No notes available. Load MIDI files first.")
        
        # Create mapping
        note_to_int = dict((note, number) for number, note in enumerate(self.pitchnames))
        int_to_note = dict((number, note) for number, note in enumerate(self.pitchnames))
        
        # Pick a random sequence from the input as a starting point
        start = np.random.randint(0, len(self.notes) - self.sequence_length)
        pattern = self.notes[start:start + self.sequence_length]
        
        print("Generating music...")
        prediction_output = []
        
        # Generate notes
        for note_index in range(num_notes):
            prediction_input = np.reshape(
                [note_to_int[n] for n in pattern],
                (1, self.sequence_length, 1)
            )
            prediction_input = prediction_input / float(self.n_vocab)
            
            # Get prediction
            prediction = self.model.predict(prediction_input, verbose=0)
            
            # Apply temperature to prediction
            prediction = np.log(prediction[0] + 1e-7) / temperature
            exp_preds = np.exp(prediction)
            prediction = exp_preds / np.sum(exp_preds)
            
            # Sample from the distribution
            index = np.random.choice(len(prediction), p=prediction)
            result = int_to_note[index]
            
            prediction_output.append(result)
            pattern.append(result)
            pattern = pattern[1:]
            
            if (note_index + 1) % 50 == 0:
                print(f"Generated {note_index + 1}/{num_notes} notes")
        
        print("Music generation complete!")
        return prediction_output
    
    def create_midi(self, prediction_output, output_file='output/generated_music.mid'):
        """
        Convert the output from the prediction to MIDI file
        
        Args:
            prediction_output: List of notes/chords to convert
            output_file: Path to save the MIDI file
        """
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        offset = 0
        output_notes = []
        
        print("Creating MIDI file...")
        
        for pattern in prediction_output:
            # Pattern is a chord
            if ('.' in pattern) or pattern.isdigit():
                notes_in_chord = pattern.split('.')
                notes = []
                for current_note in notes_in_chord:
                    new_note = note.Note(int(current_note))
                    new_note.storedInstrument = instrument.Piano()
                    notes.append(new_note)
                new_chord = chord.Chord(notes)
                new_chord.offset = offset
                output_notes.append(new_chord)
            # Pattern is a note
            else:
                new_note = note.Note(pattern)
                new_note.offset = offset
                new_note.storedInstrument = instrument.Piano()
                output_notes.append(new_note)
            
            # Increase offset each iteration
            offset += 0.5
        
        midi_stream = stream.Stream(output_notes)
        midi_stream.write('midi', fp=output_file)
        
        print(f"MIDI file saved to {output_file}")
        return output_file


if __name__ == "__main__":
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('midi_songs', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('output', exist_ok=True)
    
    print("Music Generator using Neural Networks")
    print("=" * 50)
    print("\nNote: Place your MIDI files in the 'midi_songs' directory")
    print("before running the training process.\n")
