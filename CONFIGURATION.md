# Configuration & Customization Guide

## Modifying Student Data

To change the student data, edit the `student_data` dictionary in `app.py`:

```python
def create_student_chart():
    """Create a chart from student performance data using Pandas and Matplotlib."""
    # Sample student performance data
    student_data = {
        'Student': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry'],
        'Math': [85, 92, 78, 88, 95, 82, 91, 87],
        'Science': [88, 85, 92, 90, 89, 86, 93, 85],
        'English': [92, 88, 85, 89, 91, 89, 88, 90],
        'History': [80, 89, 88, 92, 87, 88, 90, 89]
    }
```

### Example: Add New Student
```python
student_data = {
    'Student': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry', 'Iris'],
    'Math': [85, 92, 78, 88, 95, 82, 91, 87, 90],
    'Science': [88, 85, 92, 90, 89, 86, 93, 85, 91],
    'English': [92, 88, 85, 89, 91, 89, 88, 90, 87],
    'History': [80, 89, 88, 92, 87, 88, 90, 89, 85]
}
```

### Example: Add New Subject
```python
student_data = {
    'Student': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry'],
    'Math': [85, 92, 78, 88, 95, 82, 91, 87],
    'Science': [88, 85, 92, 90, 89, 86, 93, 85],
    'English': [92, 88, 85, 89, 91, 89, 88, 90],
    'History': [80, 89, 88, 92, 87, 88, 90, 89],
    'PE': [90, 88, 85, 92, 95, 91, 89, 88]
}
```

**Note**: If you add new subjects, the chart generation and HTML will automatically adapt.

## Customizing Chart Appearance

### Change Chart Title
Find this line in `create_student_chart()`:
```python
fig.suptitle('Student Performance Statistics', fontsize=16, fontweight='bold')
```

Change to:
```python
fig.suptitle('Class Performance Report', fontsize=18, fontweight='bold')
```

### Change Chart Size
Find this line:
```python
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
```

Options:
- `figsize=(12, 8)` - Smaller
- `figsize=(16, 12)` - Larger
- `figsize=(20, 15)` - Very large

### Change Chart Colors

**Bar Chart Color** (Line 44):
```python
axes[0, 0].bar(df['Student'], df['Average'], color='steelblue', alpha=0.8)
```

Change `color='steelblue'` to other options:
- `'crimson'` - Red
- `'forestgreen'` - Green
- `'royalblue'` - Blue
- `'darkorange'` - Orange
- `'purple'` - Purple
- `'teal'` - Teal

**Line Chart Color** (Line 54):
```python
axes[0, 1].plot(subjects, avg_by_subject, marker='o', linewidth=2, markersize=8, color='darkgreen')
```

**Heatmap Colormap** (Line 62):
```python
im = axes[1, 0].imshow(subject_data.T, cmap='RdYlGn', aspect='auto', vmin=75, vmax=100)
```

Change `cmap='RdYlGn'` to:
- `'viridis'` - Purple to yellow
- `'plasma'` - Pink to yellow
- `'twilight'` - Purple to pink
- `'cool'` - Cyan to magenta
- `'hot'` - Black to red to yellow
- `'gray'` - Grayscale

### Change Chart Resolution
Find this line:
```python
plt.savefig(chart_path, dpi=100, bbox_inches='tight')
```

Options:
- `dpi=72` - Web quality (smaller file)
- `dpi=100` - Current setting (balanced)
- `dpi=300` - High quality (larger file, print quality)

## Customizing Web Interface

### Change Page Title
In `templates/index.html`, find:
```html
<title>Student Performance Statistics</title>
```

Change to:
```html
<title>Class Performance Dashboard</title>
```

### Change Background Color
Find this CSS:
```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

Examples:
```css
/* Blue to cyan */
background: linear-gradient(135deg, #667eea 0%, #00d4ff 100%);

/* Green to teal */
background: linear-gradient(135deg, #00d084 0%, #008b8b 100%);

/* Orange to red */
background: linear-gradient(135deg, #ff9a00 0%, #ff2e63 100%);

/* Solid color */
background: #f0f0f0;
```

### Change Text Colors
```css
h1 {
    color: #333;  /* Change to #ff2e63, #008b8b, #333, etc. */
}

h3 {
    color: #333;  /* Change to any hex color */
}
```

### Change Table Styling
Header background color:
```css
.table thead {
    background-color: #667eea;  /* Change to any color */
}
```

Row hover color:
```css
.table tbody tr:hover {
    background-color: #e8eaf6;  /* Change to any light color */
}
```

## Flask Configuration

### Change Port
Default port is 5000. To change, edit the last line in `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, port=8080)  # Change 8080 to desired port
```

### Disable Debug Mode (Production)
```python
if __name__ == '__main__':
    app.run(debug=False)  # Disable debug for production
```

### Allow External Access
By default, Flask only listens on localhost. To allow external access:

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
```

## Environment Variables

You can also use environment variables for configuration:

```python
import os

DEBUG = os.getenv('DEBUG', 'True') == 'True'
PORT = int(os.getenv('PORT', 5000))
HOST = os.getenv('HOST', 'localhost')

if __name__ == '__main__':
    app.run(debug=DEBUG, host=HOST, port=PORT)
```

Then run with:
```bash
set DEBUG=False
set PORT=8080
python app.py
```

## Performance Tuning

### Cache Chart
To avoid regenerating the chart every request, add caching:

```python
import time
from functools import lru_cache

last_chart_time = 0
cached_df = None

def create_student_chart():
    global last_chart_time, cached_df
    current_time = time.time()
    
    # Regenerate chart only every 5 minutes (300 seconds)
    if current_time - last_chart_time > 300:
        # ... chart generation code ...
        last_chart_time = current_time
        cached_df = df
    
    return cached_df
```

## Common Customizations

### 1. Add School/Class Name
Edit `templates/index.html`:
```html
<h1>📊 Lincoln High School - Period 3 Performance Dashboard</h1>
```

### 2. Change School Logo
Add image tag in template:
```html
<div class="logo-section">
    <img src="{{ url_for('static', filename='logo.png') }}" alt="School Logo" style="width: 100px; margin-bottom: 20px;">
</div>
```

Then place `logo.png` in the `static/` folder.

### 3. Add Disclaimer Text
In `templates/index.html`, add before footer:
```html
<div class="alert alert-info">
    <strong>Note:</strong> This report contains confidential student information. 
    Please handle appropriately.
</div>
```

### 4. Add Export Button
```html
<button class="btn btn-primary" onclick="window.print()">Print Report</button>
<button class="btn btn-secondary" onclick="downloadChart()">Download Chart</button>
```

## Troubleshooting Configuration

### Chart Not Updating
- Clear the `static/student_performance.png` file
- Restart the Flask server
- Clear browser cache (Ctrl+F5 or Cmd+Shift+R)

### Port Already in Use
```bash
# Find and kill the process using the port
# On Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### CSS Not Applying
- Clear browser cache
- Hard refresh (Ctrl+Shift+R)
- Check Bootstrap CDN is accessible

### Image Not Displaying
- Verify file exists in `static/student_performance.png`
- Check Flask is serving static files correctly
- Verify image file isn't corrupted

## Best Practices

1. **Always test changes locally first**
2. **Keep backup of original data**
3. **Use version control (Git) for changes**
4. **Comment your modifications**
5. **Test on multiple browsers**
6. **Validate data before displaying**
7. **Use meaningful variable names**

---

For more information, see:
- README.md - Full documentation
- QUICKSTART.md - Quick reference
- EXPERIMENT_SUMMARY.md - Implementation details

