# Calorie Budget Tracker

A command-line Python tool that helps calculate your remaining daily calorie budget based on your BMR, calories burned, calories consumed, and target deficit.

---

The program uses the formula:

**BMR estimate + burned calories – calorie deficit – consumed calories = remaining calories**

At startup, it reads values from `save.json` and automatically resets daily values if the saved date does not match today’s date.


The BMR estimate is calculated by dividing the BMR by 24 *(the base number of calories burned per hour)* and multiplying it by the number of hours remaining in the day *(using the DATE variable obtained at the start of the program)*
