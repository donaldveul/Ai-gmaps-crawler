
import os
import json
import asyncio
from apify_client import ApifyClient
from openai import OpenAI

class GoogleMapsAICrawler:
    def __init__(self, openai_api_key):
        self.client = OpenAI(api_key=openai_api_key)

    async def scrape_and_analyze(self, search_query, location, num_results=10):
        print(f"Searching Google Maps for '{search_query}' in '{location}'...")

        # --- Step 1: Simulate Google Maps Scraping (Conceptual) ---
        # In a real Apify Actor, you would integrate with a dedicated Google Maps Scraper Actor
        # (e.g., apify/google-maps-scraper) to get actual data.
        # For this example, we'll use mock data.
        scraped_data = self._get_mock_gmaps_data(search_query, location, num_results)

        if not scraped_data:
            return {"status": "No results found", "query": search_query, "location": location}

        analyzed_results = []
        for business in scraped_data:
            print(f"Analyzing business: {business["name"]}...")
            ai_analysis = await self._perform_ai_analysis(business)
            analyzed_results.append({
                "business_data": business,
                "ai_analysis": ai_analysis
            })
        
        return {"status": "Success", "query": search_query, "location": location, "results": analyzed_results}

    async def _perform_ai_analysis(self, business_data):
        # This function will use OpenAI to perform sentiment analysis, lead scoring, etc.
        prompt = f"""
        Analyze the following business data from Google Maps and provide:
        1. A sentiment summary of its reviews (e.g., 'Mostly positive, but some complaints about service speed').
        2. A lead score (1-10) indicating its potential as a client for AI automation services.
        3. One key strength and one key weakness based on the data.

        Business Name: {business_data.get("name")}
        Address: {business_data.get("address")}
        Rating: {business_data.get("rating")}
        Review Count: {business_data.get("reviews_count")}
        Website: {business_data.get("website")}
        Reviews Snippets: {business_data.get("reviews_snippets", "No reviews available.")}

        FORMAT:
        Return your response as a JSON object with keys: 'sentiment_summary', 'lead_score', 'strength', 'weakness'.
        """
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": "You are an expert business analyst and lead qualifier."}, {"role": "user", "content": prompt}],
                response_format={ "type": "json_object" }
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": str(e), "sentiment_summary": "N/A", "lead_score": 0, "strength": "N/A", "weakness": "N/A"}

    def _get_mock_gmaps_data(self, search_query, location, num_results):
        # Mock function to simulate data from a Google Maps Scraper
        mock_data = [
            {
                "name": "Local Cafe",
                "address": "123 Main St, {location}",
                "rating": 4.5,
                "reviews_count": 150,
                "website": "localcafe.com",
                "reviews_snippets": ["Great coffee!", "Slow service during peak hours.", "Cozy atmosphere."]
            },
            {
                "name": "Tech Solutions Inc.",
                "address": "456 Tech Ave, {location}",
                "rating": 3.8,
                "reviews_count": 45,
                "website": "techsolutions.com",
                "reviews_snippets": ["Good technical support.", "Outdated website.", "Friendly staff."]
            },
            {
                "name": "Healthy Eats Diner",
                "address": "789 Food Blvd, {location}",
                "rating": 4.9,
                "reviews_count": 300,
                "website": "healthyeats.net",
                "reviews_snippets": ["Amazing healthy options!", "A bit pricey.", "Always fresh ingredients."]
            }
        ]
        return mock_data[:num_results]

async def main():
    apify_client = ApifyClient(os.environ["APIFY_TOKEN"])

    actor_input_record = await apify_client.key_value_store("default").get_record("INPUT")
    if not actor_input_record or not actor_input_record.get("value"):
        print("No input found!")
        return
    
    actor_input = actor_input_record["value"]

    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        await apify_client.push_data({"status": "Error", "message": "Missing OPENAI_API_KEY in environment variables."})
        return

    crawler = GoogleMapsAICrawler(openai_key)

    search_query = actor_input.get("search_query")
    location = actor_input.get("location")
    num_results = actor_input.get("num_results", 10)

    if not search_query or not location:
        raise ValueError("search_query and location are required input fields.")

    results = await crawler.scrape_and_analyze(search_query, location, num_results)

    await apify_client.dataset("default").push_items([results])
    print("Google Maps AI Crawler finished!")

if __name__ == "__main__":
    asyncio.run(main())
