# Used Car Price Insight Assistant

## Project Summary

The **Used Car Price Insight Assistant** is a web application developed using Generative AI to help people understand whether a used car is worth its asking price. Buying a pre-owned car can be confusing, especially when it is difficult to know whether the seller is asking for a fair price. This application makes the process easier by comparing a selected car with similar vehicles in the dataset and showing whether its price is Fair, High, or Low.

The application is built using **Python, Streamlit, Pandas, and the Groq API**. It uses a structured dataset containing used car details and processes the information based on the user's selection. Pandas is used to find similar vehicles and calculate their median selling price. This calculated value acts as a reference for evaluating the asking price of the selected car.

One of the main features is the rule-based price comparison. Based on the difference between the selected car's asking price and the median price of similar vehicles, the application displays one of three results: **Fair, High, or Low**. This makes the price evaluation easier to understand and ensures that the main result comes from data calculations rather than an AI prediction.

The application also uses the **Groq API** to generate AI-based explanations for the price comparison. These explanations help users understand why a particular price verdict was given and provide additional information about the comparison. By combining data analysis with AI-generated explanations, the application makes the results more useful and easier to follow.

During development, importance was given to keeping the price calculations separate from AI-generated responses. The application uses the available dataset for its comparisons, while AI is used to explain the results. The insights are intended to support the user's initial price evaluation and should not be treated as a guarantee of a car's actual market value.

Through this project, I learned how Python, Pandas, Streamlit, and Generative AI can work together to solve a practical problem. The Used Car Price Insight Assistant shows how data analysis and AI can help people compare used car prices, understand the results, and make more informed purchasing decisions.
