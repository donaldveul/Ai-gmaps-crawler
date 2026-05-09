# AI-Enhanced Google Maps Crawler Deployment and Monetization Guide

This guide provides step-by-step instructions for deploying your **AI-Enhanced Google Maps Crawler** to the Apify Store and setting up its monetization.

## 1. Deployment Package Overview

Your AI agent is packaged with the following files:

*   `main.py`: The core Python script containing the crawler's logic and AI analysis.
*   `INPUT_SCHEMA.json`: Defines the input fields for your crawler, which Apify uses to generate a user-friendly interface.
*   `Dockerfile`: Specifies the environment and dependencies required to run your Python crawler on the Apify platform.
*   `requirements.txt`: Lists the Python libraries your crawler depends on (e.g., `apify-client`, `openai`).

## 2. Deploying Your Crawler to Apify

To deploy your crawler, you will need an Apify account and the Apify CLI installed. If you don't have them, follow the instructions on the [Apify website](https://apify.com/docs/cli) to set them up.

1.  **Log in to Apify CLI**: Open your terminal and run:
    ```bash
    apify login
    ```
    Follow the prompts to log in with your Apify account.

2.  **Initialize a New Actor**: Navigate to the directory containing your crawler files (`main.py`, `INPUT_SCHEMA.json`, `Dockerfile`, `requirements.txt`) and run:
    ```bash
    apify init ai-gmaps-crawler
    ```
    Choose `Python` as the language and `Actor` as the type. This will create a new directory `ai-gmaps-crawler` with a basic structure. You will then copy your prepared files into this new directory, overwriting the default ones.

3.  **Copy Your Crawler Files**: Copy `main.py`, `INPUT_SCHEMA.json`, `Dockerfile`, and `requirements.txt` into the `ai-gmaps-crawler` directory.

4.  **Deploy Your Actor**: Navigate into the `ai-gmaps-crawler` directory and run:
    ```bash
    apify push
    ```
    This command will upload your code to the Apify platform and build your Actor. You can monitor the build process in the Apify Console.

## 3. Setting Up Monetization

Once your Actor is deployed and successfully built, you can enable monetization through the Apify Console.

1.  **Navigate to Your Actor**: Go to the Apify Console, find your `ai-gmaps-crawler` Actor, and click on it.

2.  **Enable Monetization**: In the Actor's settings, look for the 'Monetization' tab or section. Here you can:
    *   **Choose a Pricing Model**: Apify typically offers a pay-per-use model. For this AI-enhanced crawler, a good starting point could be **$5.00 - $10.00 per 1,000 analyzed businesses**, as it provides more than just raw data.
    *   **Set Pricing Tiers**: Offer different pricing based on usage volume.
    *   **Add a Description**: Write a compelling description for your crawler, highlighting its unique AI analysis capabilities for lead scoring, sentiment, and competitive intelligence.
    *   **Add Tags**: Use relevant tags to improve discoverability on the Apify Store (e.g., "Google Maps", "Lead Generation", "AI", "Business Intelligence").

3.  **Publish to Apify Store**: After configuring monetization, you can choose to publish your Actor to the Apify Store. This makes your agent publicly available for others to use and generates income for you.

## 4. Important Considerations

*   **API Keys**: Your crawler uses the OpenAI API. Ensure that your `OPENAI_API_KEY` is handled securely. Apify allows you to store sensitive information as Actor secrets. Go to your Actor's **Settings** -> **Environment variables** and add your `OPENAI_API_KEY` as a **Secret**.
*   **Error Handling**: Implement robust error handling in your `main.py` to gracefully manage issues like API rate limits, network errors, or unexpected data formats. This improves user experience and reduces support requests.
*   **Documentation**: Provide clear and concise documentation for your crawler, explaining its inputs, outputs, and typical use cases. Emphasize the AI-driven insights it provides.
*   **Marketing**: Promote your AI-enhanced crawler on relevant platforms to attract users. Highlight its ability to provide actionable insights beyond basic data scraping.

By following these steps, your **AI-Enhanced Google Maps Crawler** will be live on the Apify Store, generating automated income as businesses leverage its advanced capabilities.
