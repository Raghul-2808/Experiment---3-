import time
import os


def simulate_voice_engine(text):
    """Simulates the computer speaking"""
    print(f"\n[🔊 AI Speaker]: {text}")
    time.sleep(1)  # Pause to make it feel real


def simulate_listening():
    """Simulates listening to a microphone"""
    print("\n[🎤 Microphone]: Listening... (Type your command below)")
    # We use input() here to simulate voice-to-text conversion
    command = input(">> ")
    return command.lower()


def main():
    simulate_voice_engine("Voice System Online. Say 'Create', 'Delete', or 'Rename'.")

    while True:
        command = simulate_listening()

        if "create" in command:
            simulate_voice_engine("I heard 'Create'. What is the file name?")
            name = simulate_listening()
            filename = f"{name}.txt"
            with open(filename, "w") as f:
                f.write("Simulated VUI")
            simulate_voice_engine(f"Created {filename}.")

        elif "delete" in command:
            simulate_voice_engine("I heard 'Delete'. Which file?")
            name = simulate_listening()
            filename = f"{name}.txt"
            if os.path.exists(filename):
                os.remove(filename)
                simulate_voice_engine(f"Deleted {filename}.")
            else:
                simulate_voice_engine("File not found.")

        elif "rename" in command:
            simulate_voice_engine("I heard 'Rename'. What is the OLD name?")
            old = simulate_listening()
            simulate_voice_engine("And the NEW name?")
            new = simulate_listening()

            try:
                os.rename(f"{old}.txt", f"{new}.txt")
                simulate_voice_engine(f"Renamed {old} to {new}.")
            except:
                simulate_voice_engine("Error finding that file.")

        elif "exit" in command:
            simulate_voice_engine("Goodbye.")
            break

        else:
            simulate_voice_engine("I didn't understand. Please try again.")


if __name__ == "__main__":
    print("---  MICROPHONE SIMULATION MODE ️ ---")

    main()