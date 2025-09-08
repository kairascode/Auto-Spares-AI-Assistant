from .database_manager import DatabaseManager
from .nlp_processor import NLPProcessor

class CustomerCareAgent:
    def __init__(self):
        """Initialize the Customer Care Agent with database and NLP components."""
        self.db = DatabaseManager()
        self.nlp = NLPProcessor()
        self.shop_info = {
            "name": "Ngara Auto Spares",
            "location": "Ngara, Nairobi, Kenya",
            "hours": "Monday-Saturday, 8:00 AM - 6:00 PM"
        }

    def process_query(self, query):
        """Process a customer query and return a response."""
        intent = self.nlp.get_intent(query)
        brand, part_name = self.nlp.extract_entities(query)
        response = ""

        if intent == "check_availability":
            response = self.handle_availability(brand, part_name)
        elif intent == "price_inquiry":
            response = self.handle_price(brand, part_name)
        elif intent == "shop_info":
            response = self.handle_shop_info()
        elif intent == "order_request":
            response = self.handle_order(brand, part_name)
        else:
            response = "Sorry, I didn't understand your request. Please ask about part availability, prices, or shop details."

        self.db.log_interaction(query, response)
        return response

    def handle_availability(self, brand, part_name):
        """Handle queries about part availability."""
        parts = self.db.query_parts(brand, part_name)
        if parts.empty:
            return f"Sorry, we don't have {part_name or 'that part'} for {brand or 'any brand'} in stock."
        else:
            part = parts.iloc[0]
            return f"Yes, we have {part['part_name']} for {part['brand']} in stock. Available: {part['stock']} units."

    def handle_price(self, brand, part_name):
        """Handle queries about part prices."""
        parts = self.db.query_parts(brand, part_name)
        if parts.empty:
            return f"Sorry, we don't have {part_name or 'that part'} for {brand or 'any brand'} in stock."
        else:
            part = parts.iloc[0]
            return f"The price for {part['part_name']} ({part['brand']}) is KES {part['price_kes']}."

    def handle_shop_info(self):
        """Handle queries about shop information."""
        return (f"Welcome to {self.shop_info['name']}!\n"
                f"Location: {self.shop_info['location']}\n"
                f"Hours: {self.shop_info['hours']}")

    def handle_order(self, brand, part_name):
        """Handle order requests (basic simulation)."""
        parts = self.db.query_parts(brand, part_name)
        if parts.empty:
            return f"Sorry, we don't have {part_name or 'that part'} for {brand or 'any brand'} in stock."
        else:
            part = parts.iloc[0]
            return (f"Order request received for {part['part_name']} ({part['brand']}). "
                    f"Please visit our shop at {self.shop_info['location']} to complete your purchase.")

    def run_cli(self):
        """Run the agent in command-line mode for testing."""
        print("Welcome to Ngara Auto Spares AI Assistant! Type 'exit' to quit.")
        while True:
            query = input("Your question: ")
            if query.lower() == "exit":
                print("Goodbye!")
                break
            response = self.process_query(query)
            print(response)

