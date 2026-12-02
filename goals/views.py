from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from django.contrib import messages

from .models import LearningGoal, Milestone
from .forms import LearningGoalForm, MilestoneForm


def is_student(user):
    return user.role == 'student' and not user.is_superuser


@login_required
@user_passes_test(is_student, login_url='login')
def goal_list(request):
    goals = LearningGoal.objects.filter(
        user=request.user
    ).select_related('skill').prefetch_related('milestones')

    return render(request, 'goals/goal_list.html', {
        'goals': goals
    })


@login_required
@user_passes_test(is_student, login_url='login')
def goal_create(request):
    if request.method == 'POST':
        form = LearningGoalForm(request.POST, user=request.user)

        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()

            messages.success(request, 'Learning goal added successfully!')
            return redirect('goal_list')
    else:
        form = LearningGoalForm(user=request.user)

    return render(request, 'goals/goal_form.html', {
        'form': form,
        'title': 'Add Learning Goal'
    })


@login_required
@user_passes_test(is_student, login_url='login')
def goal_update(request, pk):
    goal = get_object_or_404(
        LearningGoal,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = LearningGoalForm(
            request.POST,
            instance=goal,
            user=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Learning goal updated!')
            return redirect('goal_list')
    else:
        form = LearningGoalForm(instance=goal, user=request.user)

    return render(request, 'goals/goal_form.html', {
        'form': form,
        'title': 'Edit Learning Goal'
    })


@login_required
@user_passes_test(is_student, login_url='login')
def goal_delete(request, pk):
    goal = get_object_or_404(
        LearningGoal,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        goal.delete()
        messages.success(request, 'Learning goal deleted!')
        return redirect('goal_list')

    return render(request, 'goals/goal_confirm_delete.html', {
        'goal': goal
    })


@login_required
@user_passes_test(is_student, login_url='login')
def milestone_create(request, goal_id):
    goal = get_object_or_404(
        LearningGoal,
        pk=goal_id,
        user=request.user
    )

    if request.method == 'POST':
        form = MilestoneForm(request.POST)

        if form.is_valid():
            milestone = form.save(commit=False)
            milestone.goal = goal
            milestone.save()

            messages.success(request, 'Milestone added successfully!')
            return redirect('goal_list')
    else:
        form = MilestoneForm()

    return render(request, 'goals/milestone_form.html', {
        'form': form,
        'goal': goal
    })


@login_required
@user_passes_test(is_student, login_url='login')
@require_POST
def milestone_toggle(request, pk):
    milestone = get_object_or_404(
        Milestone,
        pk=pk,
        goal__user=request.user
    )

    milestone.is_completed = not milestone.is_completed
    milestone.save(update_fields=['is_completed'])

    messages.success(request, 'Milestone status updated!')
    return redirect('goal_list')


@login_required
@user_passes_test(is_student, login_url='login')
@require_POST
def milestone_delete(request, pk):
    milestone = get_object_or_404(
        Milestone,
        pk=pk,
        goal__user=request.user
    )

    milestone.delete()

    messages.success(request, 'Milestone deleted!')
    return redirect('goal_list')