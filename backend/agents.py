class AIAgent:
    def __init__(self, name: str, role: str, description: str):
        self.name = name
        self.role = role
        self.description = description

    def get_info(self):
        return {
            "name": self.name,
            "role": self.role,
            "description": self.description
        }

def get_all_agents():
    return [
        AIAgent("Alice", "AI Sales Director", "Oversees the entire sales strategy and pipeline, ensuring revenue goals are met."),
        AIAgent("Bob", "AI Sales Manager", "Manages the day-to-day operations of the sales team and tracks performance metrics."),
        AIAgent("Charlie", "AI Sales Operations", "Handles the technical systems, CRM integrations, and data analytics to streamline the sales process."),
        AIAgent("Diana", "AI BDR Agent", "Business Development Representative. Focuses on outbound prospecting and lead generation."),
        AIAgent("Eve", "AI SDR Agent", "Sales Development Representative. Focuses on inbound lead qualification and initial outreach."),
        AIAgent("Frank", "AI Account Executive", "Handles product demonstrations, negotiations, and closing deals with qualified leads."),
        AIAgent("Grace", "AI Account Manager", "Manages relationships with existing clients to ensure satisfaction and identify upsell opportunities."),
        AIAgent("Heidi", "AI Customer Success Manager (CSM)", "Ensures customers achieve their desired outcomes while using the product, reducing churn.")
    ]
