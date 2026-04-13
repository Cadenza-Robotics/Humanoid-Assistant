# Cadenza-Humanoid-Assistant: Voice-Controlled G1 Task Execution

## Project Overview

Cadenza-Humanoid-Assistant is an innovative project that brings voice control to the Unitree G1 humanoid robot, powered by the Cadenza library. This project allows users to issue natural language commands, which are then processed to generate a sequence of Cadenza motor-level action primitives for the G1 robot. It demonstrates how to build a high-level, intuitive interface for complex robotic tasks, making physical AI more accessible to a broader audience.

## Features

*   **Voice Command Interface:** Accepts natural language voice commands from the user.
*   **Speech-to-Text Conversion:** Transcribes spoken commands into text using a speech recognition engine.
*   **Natural Language Understanding (NLU):** Parses the textual commands to extract intent and relevant parameters (e.g., "walk forward 2 meters", "wave hand").
*   **Action Mapping:** Translates understood intents into a sequence of Cadenza G1 action primitives (e.g., `g1.walk_forward()`, `g1.lift_left_hand()`).
*   **Simulation and Deployment:** Supports both MuJoCo simulation for development and testing, and direct deployment to a physical Unitree G1 robot.

## How it Works

1.  **Voice Input:** The user speaks a command into a microphone.
2.  **Speech-to-Text (STT) Module:** The spoken command is captured and converted into a text string.
3.  **Natural Language Processor (NLP) Module:** The text string is fed into an NLP model (e.g., a simple rule-based parser or a small language model) that identifies the user's intent and any associated entities (e.g., action, direction, distance).
4.  **Cadenza Action Generator:** Based on the extracted intent, this component constructs a list of Cadenza G1 action calls. For example, "Go to the kitchen" might translate to `g1.walk_forward(distance_m=X)`, `g1.turn_left()`, etc.
5.  **Cadenza Execution:** The generated sequence of Cadenza actions is then executed on the G1 robot, either in MuJoCo simulation or on the physical hardware.

## Getting Started

### Prerequisites

*   A Unitree G1 robot (or access to MuJoCo for simulation).
*   A computer with Python 3.8+ and `pip` installed.
*   Cadenza library installed (refer to the main Cadenza repository for installation instructions).
*   MuJoCo physics engine installed and configured for simulation.
*   A microphone for voice input.

### Installation

1.  **Clone the Cadenza repository:**
    ```bash
    git clone https://github.com/aparekh02/cadenza.git
    cd cadenza
    ```
2.  **Install Cadenza (if not already installed):**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    pip install -e .
    ```
3.  **Navigate to the project directory:**
    ```bash
    cd /home/ubuntu/cadenza-humanoid-assistant
    ```
4.  **Install project-specific dependencies (e.g., `SpeechRecognition`, `pyaudio`, `nltk` or `spacy` for NLP):**
    ```bash
    pip install SpeechRecognition PyAudio # PyAudio might require system-level dependencies
    pip install nltk # For a simple rule-based NLP, or spacy for more advanced
    ```
    *Note: Installing `PyAudio` might require system-level packages like `portaudio19-dev` on Linux (`sudo apt-get install portaudio19-dev`).*

### Running the Project

#### Simulation Mode

To run the project in MuJoCo simulation:

```bash
python cadenza_humanoid_assistant.py sim
```

This will allow you to speak commands, and the G1 robot's actions will be simulated in the MuJoCo viewer.

#### Deployment Mode (to physical G1 robot)

To deploy to a physical G1 robot, ensure your robot is connected to the same network as your computer and you have configured SSH access (if using SSH bridge).

```bash
python cadenza_humanoid_assistant.py deploy --ip <ROBOT_IP_ADDRESS> --key <PATH_TO_SSH_KEY> # For SSH bridge
# OR
python cadenza_humanoid_assistant.py deploy --ip <ROBOT_IP_ADDRESS> --mode direct # For DDS direct
```

Replace `<ROBOT_IP_ADDRESS>` with your G1 robot's IP address and `<PATH_TO_SSH_KEY>` with the path to your SSH private key.

## Project Structure

```
cadenza-humanoid-assistant/
├── README.md
├── cadenza_humanoid_assistant.py # Main script for voice control and task execution
├── speech_to_text.py             # Handles audio input and transcription
└── nlp_parser.py                 # Parses text commands and maps to Cadenza actions
```

## Contributing

Contributions are welcome! Please refer to the main Cadenza repository for guidelines on contributing.

## License

This project is licensed under the Apache 2.0 License - see the [LICENSE](https://github.com/aparekh02/cadenza/blob/main/LICENSE) file for details.
