from flask import Flask, render_template
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import os
from io import BytesIO
import base64

app = Flask(__name__)

# Ensure the static directory exists
os.makedirs('static', exist_ok=True)
os.makedirs('templates', exist_ok=True)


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

    # Create a DataFrame
    df = pd.DataFrame(student_data)

    # Calculate average scores for each student
    df['Average'] = df[['Math', 'Science', 'English', 'History']].mean(axis=1)

    # Create the visualization
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Student Performance Statistics', fontsize=16, fontweight='bold')

    # Plot 1: Average scores by student (Bar chart)
    axes[0, 0].bar(df['Student'], df['Average'], color='steelblue', alpha=0.8)
    axes[0, 0].set_title('Average Scores by Student')
    axes[0, 0].set_ylabel('Score')
    axes[0, 0].set_xlabel('Student')
    axes[0, 0].tick_params(axis='x', rotation=45)
    axes[0, 0].grid(axis='y', alpha=0.3)

    # Plot 2: Subject performance (Line chart)
    subjects = ['Math', 'Science', 'English', 'History']
    avg_by_subject = [df[subject].mean() for subject in subjects]
    axes[0, 1].plot(subjects, avg_by_subject, marker='o', linewidth=2, markersize=8, color='darkgreen')
    axes[0, 1].set_title('Average Score by Subject')
    axes[0, 1].set_ylabel('Average Score')
    axes[0, 1].set_xlabel('Subject')
    axes[0, 1].grid(alpha=0.3)

    # Plot 3: Individual subject scores (Heatmap-style)
    subject_data = df[['Student', 'Math', 'Science', 'English', 'History']].set_index('Student')
    im = axes[1, 0].imshow(subject_data.T, cmap='RdYlGn', aspect='auto', vmin=75, vmax=100)
    axes[1, 0].set_xticks(range(len(df['Student'])))
    axes[1, 0].set_xticklabels(df['Student'], rotation=45)
    axes[1, 0].set_yticks(range(len(subjects)))
    axes[1, 0].set_yticklabels(subjects)
    axes[1, 0].set_title('Student Performance Heatmap')
    plt.colorbar(im, ax=axes[1, 0])

    # Plot 4: Box plot for each subject
    box_data = [df[subject].values for subject in subjects]
    axes[1, 1].boxplot(box_data, labels=subjects)
    axes[1, 1].set_title('Score Distribution by Subject')
    axes[1, 1].set_ylabel('Score')
    axes[1, 1].set_xlabel('Subject')
    axes[1, 1].grid(axis='y', alpha=0.3)

    # Adjust layout to prevent overlap
    plt.tight_layout()

    # Save the figure to static folder
    chart_path = 'static/student_performance.png'
    plt.savefig(chart_path, dpi=100, bbox_inches='tight')
    plt.close()

    return df


@app.route('/')
def hello_world():
    """Generate and display student performance statistics."""
    # Create the chart and get the dataframe
    df = create_student_chart()

    # Convert dataframe to HTML table
    stats_html = df.to_html(classes='table table-striped', index=False, float_format=lambda x: f'{x:.2f}')

    return render_template('index.html', stats_table=stats_html)


if __name__ == '__main__':
    app.run(debug=True)
