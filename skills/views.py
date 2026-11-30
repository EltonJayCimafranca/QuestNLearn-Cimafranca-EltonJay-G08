
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

from .models import Skill
from .forms import SkillForm


def is_student(user):
    return user.role == 'student' and not user.is_superuser


def is_admin(user):
    return user.is_superuser or user.role == 'admin'


@login_required
@user_passes_test(
    lambda user: is_student(user) or is_admin(user),
    login_url='login'
)
def skill_list(request):

    if is_admin(request.user):
        skills = Skill.objects.select_related(
            'user', 'category'
        ).all()
    else:
        skills = Skill.objects.filter(
            user=request.user
        ).select_related('category')

    return render(request, 'skills/skill_list.html', {
        'skills': skills
    })


@login_required
@user_passes_test(is_student, login_url='login')
def skill_create(request):

    if request.method == 'POST':
        form = SkillForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():
            skill = form.save(commit=False)
            skill.user = request.user
            skill.save()

            messages.success(request, 'Skill added successfully!')
            return redirect('skill_list')

    else:
        form = SkillForm(user=request.user)

    return render(request, 'skills/skill_form.html', {
        'form': form,
        'title': 'Add New Skill'
    })

@login_required
@user_passes_test(is_student, login_url='login')
def skill_update(request, pk):

    skill = get_object_or_404(
        Skill,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = SkillForm(
            request.POST,
            instance=skill,
            user=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Skill updated successfully!'
            )
            return redirect('skill_list')

    else:
        form = SkillForm(
            instance=skill,
            user=request.user
        )

    return render(request, 'skills/skill_form.html', {
        'form': form,
        'title': 'Edit Skill'
    })


@login_required
@user_passes_test(is_student, login_url='login')
def skill_delete(request, pk):

    skill = get_object_or_404(
        Skill,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        skill.delete()

        messages.success(
            request,
            'Skill deleted successfully!'
        )
        return redirect('skill_list')

    return render(request, 'skills/skill_confirm_delete.html', {
        'skill': skill
    })
