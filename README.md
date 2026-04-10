This Project is mainly to calculate BMI of a person.

# Run the app
$ uvicorn app.main:app --reload

# Test API
# load the browser with the URL
$ http://127.0.0.1:8000/docs

# Calculate the BMI by passing height and weight in the body
{
  "height": 1.75,
  "weight": 70
}

