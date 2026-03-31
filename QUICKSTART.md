# Quick Start Guide

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Run the Application
```bash
python app.py
```

## Step 3: View the Dashboard
Open your browser and navigate to:
```
http://localhost:5000/
```

## What You'll See

A professional dashboard displaying:
1. **Student Performance Chart** - A comprehensive 2x2 visualization showing:
   - Average scores by student (Bar chart)
   - Average scores by subject (Line chart)
   - Individual performance heatmap (Color-coded grid)
   - Score distribution by subject (Box plot)

2. **Statistics Table** - A detailed table with:
   - Student names
   - Individual subject scores (Math, Science, English, History)
   - Average scores per student

## Project Files

- `app.py` - Main Flask application
- `templates/index.html` - Web page template
- `static/student_performance.png` - Generated chart image
- `requirements.txt` - Project dependencies
- `README.md` - Full documentation

## Technologies Used

- **Flask** - Web framework
- **Pandas** - Data processing
- **Matplotlib** - Data visualization
- **Bootstrap** - Responsive styling

## Notes

- The chart is automatically generated when the app starts
- All data is sample data for demonstration purposes
- To modify student data, edit the `student_data` dictionary in `app.py`
- The app runs in debug mode for development (change to `debug=False` for production)

## Stopping the Application

Press `Ctrl+C` in the terminal to stop the Flask development server.

