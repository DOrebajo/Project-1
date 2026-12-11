"""Main entry point for the Lab 1 Voting Application."""

import sys
from pathlib import Path

from PyQt6 import QtWidgets

from voting_app import VotingWindow


def main() -> int:
    """Create and run the voting application."""

    # Create the PyQt6 application
    application = QtWidgets.QApplication(sys.argv)

    # Locate the Qt Designer interface
    ui_path = Path(__file__).resolve().parent / "voting_window.ui"

    # Create the voting window
    window = VotingWindow(ui_path)

    # Display the GUI
    window.show()

    # Run the application
    return application.exec()


if __name__ == "__main__":
    raise SystemExit(main())