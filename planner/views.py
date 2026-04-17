from django.shortcuts import render, redirect, get_object_or_404
from .models import Subject, StudyPlan
from datetime import date, timedelta
from openai import OpenAI
import os

client = OpenAI(
    api_key="sk-lbvVTILP1EQ0LLgZwxyGqQ",
    base_url="https://apidev.navigatelabsai.com"
)
def home(request):
    subjects = Subject.objects.all()
    return render(request, 'planner/home.html', {'subjects': subjects})

def add_subject(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        topics = request.POST.get('topics')

        Subject.objects.create(
            name=name,
            total_topics=topics
        )
        return redirect('home')

    return render(request, 'planner/add_subject.html')


def delete_subject(request, id):
    subject = get_object_or_404(Subject, id=id)
    subject.delete()
    return redirect('home')
def generate_timetable(request):
    subjects = Subject.objects.all()

    subject_list = ""
    for s in subjects:
        subject_list += f"{s.name} ({s.total_topics} topics), "

    prompt = f"""
Create a professional study timetable.

Subjects:
{subject_list}

Requirements:
- Include multiple subjects per day
- Allocate time (in hours)
- Balance easy and difficult subjects
- Include revision sessions
- Make it realistic for a student

STRICT FORMAT:
Day 1:
- Subject | Topic | Hours
- Subject | Topic | Hours

Day 2:
- Subject | Topic | Hours

Do not give explanation.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-nano",
        messages=[{"role": "user", "content": prompt}]
    )

    ai_output = response.choices[0].message.content

    return render(request, 'planner/ai_output.html', {'output': ai_output})

def timetable(request):
    plans = StudyPlan.objects.all().order_by('date')
    return render(request, 'planner/timetable.html', {'plans': plans})