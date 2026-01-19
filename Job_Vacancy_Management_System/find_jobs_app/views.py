from django.shortcuts import render,redirect
from .forms import JobVacancyForm
from .models import JobVacancy
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


@login_required(login_url='Sign_In')
def add_jobs(request):
    form = JobVacancyForm()
    if(request.method == 'POST'):
        form = JobVacancyForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('Display_Jobs')
        return HttpResponse("Error While Posting")
    template_name = 'find_jobs_app/add_jobs.html'
    context = {'form':form}
    return render(request,template_name,context)

@login_required(login_url='Sign_In')
def display_jobs(request):
    objs = JobVacancy.objects.all()
    template_name = 'find_jobs_app/display_jobs.html'
    context = {'records':objs}
    return render(request,template_name,context)

def update_jobs(request,pk):
    obj = JobVacancy.objects.get(id=pk)
    form = JobVacancyForm(instance=obj)
    if(request.method == 'POST'):
        form = JobVacancyForm(request.POST,instance=obj)
        if(form.is_valid()):
            form.save()
            return redirect('Display_Jobs')
        return HttpResponse("Error Occur While Updating Records")
    template_name = 'find_jobs_app/update_jobs.html'
    context = {'form':form}
    return render(request,template_name,context)

def delete_jobs(request,pk):
    obj = JobVacancy.objects.get(id=pk)
    if(request.method == 'POST'):
        obj.delete()
        return redirect('Display_Jobs')
    template_name = 'find_jobs_app/delete_jobs.html'
    context = {'obj':obj}
    return render(request,template_name,context)