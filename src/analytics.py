import pandas as pd
from src.database import FoodDB

class FoodAnalytics:
    """
    Handles business logic and complex SQL queries for the Streamlit App.
    """
    def __init__(self, db_path='database/db_files/food_waste.db'):
        self.db = FoodDB(db_path)

    def get_kpis(self):
        """Returns high-level metrics for the dashboard."""
        metrics = {}
        metrics['total_providers'] = self.db.run_query("SELECT COUNT(*) FROM Providers").iloc[0, 0]
        metrics['total_receivers'] = self.db.run_query("SELECT COUNT(*) FROM Receivers").iloc[0, 0]
        metrics['active_listings'] = self.db.run_query("SELECT COUNT(*) FROM Food_Listings WHERE Quantity > 0").iloc[0, 0]
        metrics['meals_saved'] = self.db.run_query("SELECT COUNT(*) FROM Claims WHERE Status = 'Completed'").iloc[0, 0]
        return metrics

    # --- Q1-Q4: Providers & Receivers Analysis ---
    def get_providers_by_city(self):
        query = """
        SELECT City, COUNT(*) as Count 
        FROM Providers 
        GROUP BY City 
        ORDER BY Count DESC
        """
        return self.db.run_query(query)

    def get_provider_types(self):
        query = """
        SELECT Type, COUNT(*) as Count 
        FROM Providers 
        GROUP BY Type
        """
        return self.db.run_query(query)

    # --- Q5-Q7: Food Listings Analysis ---
    def get_food_distribution_by_type(self):
        query = """
        SELECT Food_Type, SUM(Quantity) as Total_Quantity 
        FROM Food_Listings 
        GROUP BY Food_Type
        """
        return self.db.run_query(query)
    
    def get_top_locations_listings(self):
        query = """
        SELECT Location, COUNT(*) as Listings_Count 
        FROM Food_Listings 
        GROUP BY Location 
        ORDER BY Listings_Count DESC 
        LIMIT 10
        """
        return self.db.run_query(query)

    # --- Q8-Q10: Claims & Distribution ---
    def get_claim_status_distribution(self):
        query = """
        SELECT Status, COUNT(*) as Count 
        FROM Claims 
        GROUP BY Status
        """
        return self.db.run_query(query)

    def get_top_donors(self):
        """Returns providers with the most completed claims."""
        query = """
        SELECT p.Name, COUNT(c.Claim_ID) as Successful_Donations
        FROM Providers p
        JOIN Food_Listings f ON p.Provider_ID = f.Provider_ID
        JOIN Claims c ON f.Food_ID = c.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY p.Name
        ORDER BY Successful_Donations DESC
        LIMIT 10
        """
        return self.db.run_query(query)

    # --- Q11-Q13: Detailed Insights ---
    def get_popular_meal_types(self):
        query = """
        SELECT Meal_Type, COUNT(*) as Request_Count 
        FROM Food_Listings 
        GROUP BY Meal_Type 
        ORDER BY Request_Count DESC
        """
        return self.db.run_query(query)