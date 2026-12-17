# Reflection: What AI Did Well and Where It Failed

**Name:** Hema P  
**Course:** T.I.M.E. Generative AI Module  
**Project:** Used Car Price Insight Assistant

## What AI Did Well

- **Faster development.** AI helped me get started with my Used Car Price Insight Assistant by providing coding guidance, project structure and explanations. It reduced the time needed to understand and develop the application.
- **Data analysis support.** AI helped me understand used car details such as brand, model, manufacturing year, kilometres driven, fuel type, number of owners and asking price.
- **Clear explanations.** AI helped explain whether a car's asking price is Fair, High or Low by comparing it with similar cars.
- **Useful suggestions.** AI helped generate pre-purchase checklists based on the car's fuel type and age, along with negotiation points to support buyers.

## Where AI Failed

- **Inconsistent suggestions.** AI sometimes provided different suggestions for similar inputs, so the results needed to be verified.
- **Incorrect conclusions.** AI-generated price suggestions could be misleading if they were not supported by proper comparable car data.
- **Generic recommendations.** Sometimes AI provided general negotiation points and checklists that needed to be more relevant to the selected car.
- **Limited information.** AI cannot identify the actual physical condition of a used car because the dataset does not contain complete information about its condition.

## What I Changed Because of It

- Used pandas to filter comparable cars based on the same model, manufacturing year and kilometres driven.
- Used the median price of comparable cars to determine whether the asking price is Fair, High or Low.
- Applied a rule-based approach so the final price verdict is calculated using pandas rather than depending entirely on AI.
- Ensured that the application displays "Not enough data" when fewer than three comparable cars are available.
- Used Groq API to generate price explanations, pre-purchase checklists and negotiation suggestions.
- Focused on handling empty files, invalid data and API errors to make the application more reliable.
- Ensured that the application provides price estimates rather than claiming an exact market valuation.

## My Honest Conclusion

AI is a valuable assistant for analysing data, explaining concepts and supporting project development, but it cannot always be considered a reliable final authority. Through my **Used Car Price Insight Assistant** project, I learned that AI can help compare car prices, generate useful suggestions and simplify decision-making. However, its results must be verified with accurate data and proper calculations. The most important lesson I learned from this module is: **AI suggests, I verify, and code or a human makes the final decision.** I now make sure to validate AI-generated information before using or submitting it.