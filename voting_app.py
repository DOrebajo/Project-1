"""PyQt6 window behavior for the voting application."""

import csv
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox

from vote_manager import VoteManager


class VotingWindow(QMainWindow):
    """Connect the Qt Designer interface to the voting logic."""

    def __init__(self, ui_file: Path) -> None:
        """Load the interface and initialize voting controls."""
        super().__init__()
        uic.loadUi(str(ui_file), self)

        data_file = Path(__file__).resolve().parent / "data" / "votes.csv"

        try:
            self.vote_manager = VoteManager(data_file)
        except (OSError, csv.Error, UnicodeError, ValueError) as error:
            QMessageBox.critical(
                self,
                "Voting Data Error",
                f"The voting data could not be loaded:\n{error}",
            )
            raise

        # Connect buttons to their functions
        self.submitVoteButton.clicked.connect(self.submit_vote)
        self.refreshButton.clicked.connect(self.refresh_totals)
        self.idInput.returnPressed.connect(self.submit_vote)

        self.idInput.setFocus()
        self.refresh_totals()

        self.show_message(
            "Enter your ID and select a candidate.",
            "info"
        )

    def show_message(self, message: str, message_type: str) -> None:
        """Display messages using different colors."""

        colors = {
            "info": "#245A91",
            "success": "#247A3D",
            "error": "#B42318",
            "warning": "#9A6700",
        }

        color = colors.get(message_type, colors["info"])

        self.statusLabel.setStyleSheet(
            f"color: {color}; font-weight: bold; padding: 6px;"
        )

        self.statusLabel.setText(message)

    def submit_vote(self) -> None:
        """Validate voter information and submit a vote."""

        voter_id = self.idInput.text().strip()

        if self.janeRadioButton.isChecked():
            candidate = "Jane"

        elif self.johnRadioButton.isChecked():
            candidate = "John"

        else:
            self.show_message(
                "Please select a candidate.",
                "warning"
            )
            return

        try:
            saved_candidate = self.vote_manager.cast_vote(
                voter_id,
                candidate
            )

        except ValueError as error:
            message = str(error)
            message_type = "error"

            if message.startswith("Already voted"):
                message_type = "warning"

            self.show_message(message, message_type)
            self.idInput.setFocus()
            self.idInput.selectAll()
            return

        except (OSError, csv.Error) as error:
            self.show_message(
                f"Could not save the vote: {error}",
                "error"
            )
            return

        self.show_message(
            f"Thank you. Your vote for {saved_candidate} was recorded.",
            "success"
        )

        self.idInput.clear()

        self.janeRadioButton.setAutoExclusive(False)
        self.johnRadioButton.setAutoExclusive(False)

        self.janeRadioButton.setChecked(False)
        self.johnRadioButton.setChecked(False)

        self.janeRadioButton.setAutoExclusive(True)
        self.johnRadioButton.setAutoExclusive(True)

        self.refresh_totals()
        self.idInput.setFocus()

    def refresh_totals(self) -> None:
        """Update candidate totals and overall vote count."""

        vote_counts = self.vote_manager.get_vote_counts()

        self.janeCountLabel.setText(
            str(vote_counts["Jane"])
        )

        self.johnCountLabel.setText(
            str(vote_counts["John"])
        )

        self.totalCountLabel.setText(
            str(self.vote_manager.get_total_votes())
        )
