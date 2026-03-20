Project: Can We Predict Mess Food Quality

Why I did this?
In our hostel, mess food is always unpredictable. Sometimes the menu looks good but the food turns out bad, and sometimes it’s the opposite.

I wanted to check if it is possible to predict how good or bad the food will be using simple machine learning.

Data Collection:
I created a small dataset manually by observing daily meals.
For each day, I recorded:
Day of the week
Whether it was a special day
Items in the menu (like paneer, dal, fry, sweet)
A rating from 1 to 5 based on my experience
One issue I faced is that ratings are subjective. My mood or expectations might have influenced the rating.

What I tried:
Initially, I tried using only the day of the week to predict ratings, but it didn’t work well because food quality varies even on the same day.
Then I added features like menu items (paneer, dal, etc.), which improved the model slightly.
However, due to the small dataset, the model still struggles to learn clear patterns.

Model Used:
I used a simple Linear Regression model from sklearn.
The model tries to assign weights to each feature and combine them to predict a rating.

Observations:
After running the model, I noticed that the predictions are not very accurate. In many cases, the model predicts values close to 3 even when the actual rating is 2 or 4.
One pattern I observed is that the model struggles when the same type of food gives different experiences on different days. For example, even when paneer is present, the rating is not always high.
Also, the model seems to perform slightly better in identifying very bad food (rating 1–2) compared to medium or good food.
Overall, the predictions are somewhat close but not reliable enough to fully depend on.

Results:
The model is not very accurate, but it gives rough predictions.
It can sometimes estimate whether the food will be bad or okay, but it cannot predict exact ratings properly.

What I learned:
This project helped me understand that real-world data is very different from clean datasets.

Some key learnings:
Small datasets lead to poor predictions
Many important factors are missing (like cooking quality, ingredients, etc.)
Machine learning models depend heavily on the quality of data

Future Improvements:
If I continue this project, I would:
Collect data for a longer period (1–2 months)
Take ratings from multiple students instead of just myself
Add more features like crowd, time, or type of meal

Conclusion:
The model is not very reliable right now, but the process helped me understand how machine learning works in real-life situations.