# 3. Decision Making
        if "YES" in ai_response.upper():
            # If AI sentiment is positive, approve the status
            self.status = "Approved"
            self.decision_reason = ai_response
        else:
            # If AI sentiment is negative or uncertain, reject
            self.status = "Rejected"
            self.decision_reason = ai_response