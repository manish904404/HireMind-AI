class ActionService:
    @staticmethod
    def router(user_query):
        """
        Route user query to appropriate action.

        Args:
            user_query (str): User query

        Returns:
            str: Action type
        """
        query = user_query.lower()

        if "email" in query:
            return "email"
        elif "schedule" in query or "calendar" in query:
            return "calendar"
        else:
            return "chat"

    @staticmethod
    def send_email(candidate_email, decision):
        """
        Simulate sending email.

        Args:
            candidate_email (str): Candidate email
            decision (str): Hiring decision

        Returns:
            str: Success message
        """
        return f"""
📧 Email Sent Successfully

Candidate: {candidate_email}

Status: {decision}
"""

    @staticmethod
    def check_calendar():
        """
        Get available interview slots.

        Returns:
            list: List of available slots
        """
        return [
            "10 May - 10:00 AM",
            "10 May - 2:00 PM",
            "11 May - 11:30 AM",
            "12 May - 4:00 PM"
        ]