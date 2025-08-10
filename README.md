# Blackjack Neural Bot

## Overview
This project implements a Blackjack gambling bot using neural networks. The bot is designed to play the game of Blackjack by making decisions based on its hand and the dealer's visible card. The neural network is trained to optimize the bot's performance over time.

## Project Structure
```
blackjack-neural-bot
├── src
│   ├── bot
│   │   └── blackjack_bot.py       # Contains the BlackjackBot class for game logic
│   ├── neural_network
│   │   └── model.py                # Defines the neural network architecture
│   ├── utils
│   │   └── helpers.py              # Utility functions for game mechanics
│   └── main.py                     # Entry point for the application
├── requirements.txt                # Lists project dependencies
└── README.md                       # Project documentation
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd blackjack-neural-bot
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the Blackjack bot, execute the following command:
```
python src/main.py
```

## Functionality
- **BlackjackBot**: Implements the logic for playing Blackjack, including methods for making moves and evaluating hands.
- **Neural Network**: Trains a model to predict the best moves based on the current game state.
- **Utilities**: Provides helper functions for calculating hand values, shuffling the deck, and dealing cards.

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.