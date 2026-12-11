import csv
from pathlib import Path
from datetime import datetime


class VoteManager:
    """Stores votes and prevents duplicate voter IDs."""

    def __init__(self, data_file: Path) -> None:
        self.data_file = data_file
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

        if not self.data_file.exists():
            with self.data_file.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["voter_id", "candidate", "timestamp"])

        self.votes = self.load_votes()

    def load_votes(self) -> list:
        """Load existing votes from the CSV file."""
        votes = []

        with self.data_file.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                votes.append(row)

        return votes

    def cast_vote(self, voter_id: str, candidate: str) -> None:
        """Validate and save a vote."""
        voter_id = voter_id.strip()

        if not voter_id:
            raise ValueError("Please enter your voter ID.")

        if not voter_id.replace("-", "").isalnum():
            raise ValueError("ID must contain only letters, numbers, or hyphens.")

        if not 4 <= len(voter_id) <= 20:
            raise ValueError("ID must be between 4 and 20 characters.")

        if candidate not in ["Jane", "John"]:
            raise ValueError("Please select a candidate.")

        for vote in self.votes:
            if vote["voter_id"].lower() == voter_id.lower():
                raise ValueError("This voter ID has already voted.")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        new_vote = {
            "voter_id": voter_id,
            "candidate": candidate,
            "timestamp": timestamp
        }

        with self.data_file.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["voter_id", "candidate", "timestamp"]
            )
            writer.writerow(new_vote)

        self.votes.append(new_vote)

    def get_totals(self) -> dict:
        """Return the vote totals for each candidate."""
        totals = {"Jane": 0, "John": 0}

        for vote in self.votes:
            candidate = vote["candidate"]
            if candidate in totals:
                totals[candidate] += 1

        return totals
