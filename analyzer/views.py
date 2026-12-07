
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import SignUpForm
from .models import StudentProfile, CareerAnalysis

from .nlp_engine import extract_skills, categorize_skills
from .career_engine import (
    calculate_career_readiness,
    CAREER_REQUIREMENTS,
)
from .graph_engine import build_skill_graph
from .roadmap_engine import generate_learning_roadmap


def home(request):
    return render(request, 'analyzer/home.html')


def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            StudentProfile.objects.create(user=user)
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()

    return render(request, 'analyzer/signup.html', {'form': form})


@login_required
def dashboard(request):
    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    return render(request, 'analyzer/dashboard.html', {
        'profile': profile,
    })


@login_required
def analyze(request):
    if request.method != 'POST':
        return redirect('dashboard')

    skills_text = request.POST.get('skills', '').strip()
    career = request.POST.get('career', '').strip()

    if not skills_text or career not in CAREER_REQUIREMENTS:
        return render(request, 'analyzer/dashboard.html', {
            'error': 'Please enter your skills and select a valid career.'
        })

    user_skills = extract_skills(skills_text)

    if not user_skills:
        return render(request, 'analyzer/dashboard.html', {
            'error': 'No recognised skills found. Try Python, SQL, Django, ML, etc.'
        })

    categories = categorize_skills(user_skills)
    analysis = calculate_career_readiness(user_skills, career)
    graph_data = build_skill_graph(career, user_skills)
    roadmap = generate_learning_roadmap(career, user_skills)

    # Save the student's latest skill profile.
    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )
    profile.skills_text = skills_text
    profile.save()

    # Save this analysis in the student's history.
    CareerAnalysis.objects.create(
        user=request.user,
        career=career,
        skills=user_skills,
        score=analysis['score'],
        matched_skills=analysis['matched_skills'],
        missing_skills=analysis['missing_skills'],
    )

    context = {
        'skills': user_skills,
        'categories': categories,
        'career': career,
        'score': analysis['score'],
        'matched_skills': analysis['matched_skills'],
        'missing_skills': analysis['missing_skills'],
        'total_required': analysis['total_required'],
        'graph_data': graph_data,
        'roadmap': roadmap,
    }

    return render(request, 'analyzer/result.html', context)


@login_required
def simulate(request):
    if request.method != 'POST':
        return redirect('dashboard')

    original_skills_text = request.POST.get(
        'original_skills', ''
    ).strip()
    career = request.POST.get('career', '').strip()
    hypothetical_text = request.POST.get(
        'hypothetical_skills', ''
    ).strip()

    if career not in CAREER_REQUIREMENTS:
        return redirect('dashboard')

    original_skills = extract_skills(original_skills_text)
    hypothetical_skills = extract_skills(hypothetical_text)

    if not original_skills:
        return redirect('dashboard')

    new_skills = [
        skill for skill in hypothetical_skills
        if skill not in original_skills
    ]

    if not new_skills:
        return render(request, 'analyzer/simulation.html', {
            'error': 'Please enter at least one new recognised skill.',
            'career': career,
        })

    simulated_skills = list(dict.fromkeys(
        original_skills + new_skills
    ))

    original_analysis = calculate_career_readiness(
        original_skills, career
    )

    simulated_analysis = calculate_career_readiness(
        simulated_skills, career
    )

    newly_matched = sorted(
        set(simulated_analysis['matched_skills'])
        - set(original_analysis['matched_skills'])
    )

    context = {
        'career': career,
        'original_score': original_analysis['score'],
        'simulated_score': simulated_analysis['score'],
        'score_change': (
            simulated_analysis['score'] - original_analysis['score']
        ),
        'original_skills': original_skills,
        'new_skills': new_skills,
        'newly_matched': newly_matched,
        'remaining_missing': simulated_analysis['missing_skills'],
    }

    return render(request, 'analyzer/simulation.html', context)


@login_required
def history(request):
    analyses = CareerAnalysis.objects.filter(
        user=request.user
    )

    return render(request, 'analyzer/history.html', {
        'analyses': analyses,
    })
